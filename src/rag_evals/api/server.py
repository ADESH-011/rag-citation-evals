"""Production RAG pipeline server wiring security, routing, verification, faithfulness, and telemetry."""

from collections import deque
import copy
import threading
import time
from typing import Any, Deque, Dict, List

from rag_evals.api.health import HealthChecker
from rag_evals.api.schemas import CitationInfo, QueryRequest, QueryResponse
from rag_evals.config import AppConfig, load_config
from rag_evals.eval.faithfulness import FaithfulnessJudge
from rag_evals.generation.confidence import ConfidenceScorer
from rag_evals.generation.generator import GroundedGenerator, REFUSAL_STRING
from rag_evals.generation.verifier import CitationVerifier
from rag_evals.observability.alert_rules import AlertRuleEngine
from rag_evals.observability.metrics_aggregator import MetricsAggregator
from rag_evals.retrieval.hybrid import HybridRetriever
from rag_evals.retrieval.intent_classifier import QueryIntent
from rag_evals.retrieval.query_router import QueryRouter
from rag_evals.retrieval.reranker import CrossEncoderReranker
from rag_evals.security.guardrails import SecurityGuardrail
from rag_evals.security.output_guard import OutputGuard
from rag_evals.security.pii_scrubber import PIIScrubber
from rag_evals.ui.highlighter import TextHighlighter


class RAGApiServer:
    """Thread-safe orchestrator used by FastAPI HTTP routes, RAGClient, and Streamlit UI."""

    def __init__(self, config: AppConfig | None = None):
        self.config = config or load_config()
        self.retriever = HybridRetriever(self.config)
        self.reranker = CrossEncoderReranker(top_n=self.config.top_n_rerank, config=self.config)
        self.generator = GroundedGenerator(self.config)
        self.metrics = MetricsAggregator()
        self.alert_engine = AlertRuleEngine()
        self.health_checker = HealthChecker(data_dir=str(self.config.raw_data_dir.parent))

        self._lock = threading.Lock()
        self.blocked_count: int = 0
        self.refusal_count: int = 0
        self.failed_citation_count: int = 0
        self.faithfulness_history: Deque[float] = deque(maxlen=1000)

        self.router = QueryRouter()
        self.router.register(QueryIntent.COMPARISON, lambda base_k: max(base_k, 10))
        self.router.register(QueryIntent.PROCEDURAL, lambda base_k: max(base_k, 7))
        self.router.register(QueryIntent.DEFINITION, lambda base_k: max(base_k, 3))
        self.router.register(QueryIntent.FACTUAL, lambda base_k: max(base_k, 5))
        self.router.register(QueryIntent.UNANSWERABLE, lambda _base_k: 0)
        self.router.set_default(lambda base_k: max(base_k, 1))

    def _avg_faithfulness(self) -> float:
        if not self.faithfulness_history:
            return 1.0
        return round(sum(self.faithfulness_history) / len(self.faithfulness_history), 4)

    def _build_alerts(self, extra: List[str] | None = None) -> List[str]:
        summary = self.metrics.summary()
        summary["cfi"] = self._avg_faithfulness()
        alerts = self.alert_engine.evaluate(summary)
        if extra:
            alerts.extend(extra)
        return alerts

    def get_metrics(self) -> Dict[str, Any]:
        with self._lock:
            summary = self.metrics.summary()
            summary["avg_faithfulness"] = self._avg_faithfulness()
            summary["blocked_count"] = self.blocked_count
            summary["refusal_count"] = self.refusal_count
            summary["failed_citation_count"] = self.failed_citation_count
            summary["alerts"] = self._build_alerts()
        summary["embedding_backend"] = self.retriever.embedder.resolved_backend
        summary["reranker_backend"] = self.reranker.resolved_backend
        return summary

    def health_check(self) -> Dict[str, Any]:
        return self.health_checker.check_all()

    def compare_retrievers(self, query: str, top_k: int = 5) -> Dict[str, Any]:
        """Run BM25, Dense, Hybrid RRF, and Hybrid+Rerank side-by-side without mutating ranks across views."""
        scrubbed = PIIScrubber.scrub(query)
        guard = SecurityGuardrail.inspect(scrubbed)
        if not guard.is_safe:
            return {
                "query": scrubbed,
                "is_blocked": True,
                "blocked_patterns": guard.detected_patterns,
                "modes": {},
                "overlap_bm25_dense": 0,
                "bm25_only": [],
                "dense_only": [],
            }

        safe_q = guard.sanitized_query
        bm25_hits = self.retriever.retrieve(safe_q, top_k=top_k, mode="bm25")
        dense_hits = self.retriever.retrieve(safe_q, top_k=top_k, mode="dense")
        hybrid_hits = self.retriever.retrieve(safe_q, top_k=top_k, mode="hybrid")
        rerank_input = [
            copy.copy(c)
            for c in hybrid_hits
        ]
        for c in rerank_input:
            c.metadata = dict(c.metadata)
        rerank_hits = self.reranker.rerank(safe_q, rerank_input)

        bm25_ranks = {c.chunk_id: c.rank for c in bm25_hits}
        dense_ranks = {c.chunk_id: c.rank for c in dense_hits}
        hybrid_ranks = {c.chunk_id: c.rank for c in hybrid_hits}

        def _serialize(hits, is_reranked: bool = False) -> List[Dict[str, Any]]:
            rows = []
            for c in hits:
                h_rank = hybrid_ranks.get(c.chunk_id)
                delta = (h_rank - c.rank) if (is_reranked and h_rank is not None) else None
                rows.append({
                    "rank": c.rank,
                    "chunk_id": c.chunk_id,
                    "score": round(float(c.score), 4),
                    "file_name": c.metadata.get("file_name", ""),
                    "page_number": c.metadata.get("page_number", 1),
                    "section_title": c.metadata.get("section_title", ""),
                    "text_snippet": c.text[:220],
                    "supporting_sentence": TextHighlighter.find_supporting_sentence(c.text, safe_q),
                    "bm25_rank": bm25_ranks.get(c.chunk_id),
                    "dense_rank": dense_ranks.get(c.chunk_id),
                    "hybrid_rank": h_rank,
                    "rerank_delta": delta,
                    "pair_score": c.metadata.get("rerank_pair_score"),
                })
            return rows

        bm25_set = set(bm25_ranks.keys())
        dense_set = set(dense_ranks.keys())
        return {
            "query": safe_q,
            "is_blocked": False,
            "embedding_backend": self.retriever.embedder.resolved_backend,
            "reranker_backend": self.reranker.resolved_backend,
            "overlap_bm25_dense": len(bm25_set & dense_set),
            "bm25_only": sorted(bm25_set - dense_set),
            "dense_only": sorted(dense_set - bm25_set),
            "modes": {
                "bm25": _serialize(bm25_hits),
                "dense": _serialize(dense_hits),
                "hybrid": _serialize(hybrid_hits),
                "hybrid_rerank": _serialize(rerank_hits, is_reranked=True),
            },
        }

    def handle_query(self, req: QueryRequest) -> QueryResponse:
        start = time.perf_counter()

        # 1. Scrub PII before any routing, retrieval, or telemetry
        scrubbed_query = PIIScrubber.scrub(req.query)
        pii_redacted = scrubbed_query != req.query

        # 2. Inspect for prompt-injection / policy override patterns
        guard = SecurityGuardrail.inspect(scrubbed_query)
        if not guard.is_safe:
            latency = round((time.perf_counter() - start) * 1000, 2)
            with self._lock:
                self.blocked_count += 1
                self.metrics.record(latency, 0.0)
                alerts = self._build_alerts([f"SECURITY_BLOCK: {len(guard.detected_patterns)} pattern(s) matched"])
            return QueryResponse(
                query=scrubbed_query,
                answer="Query blocked by security guardrails due to unsafe or prompt-injection patterns.",
                is_refusal=True,
                citations=[],
                latency_ms=latency,
                confidence=0.0,
                citation_valid=False,
                faithfulness_score=0.0,
                faithfulness_backend="security_block",
                query_intent="blocked",
                pii_redacted=pii_redacted,
                is_blocked=True,
                blocked_patterns=guard.detected_patterns,
                alerts=alerts,
            )

        # 3. Route query intent to effective top_k
        safe_query = guard.sanitized_query
        intent, top_k_resolver = self.router.route(safe_query)
        effective_top_k = top_k_resolver(max(0, req.top_k)) if top_k_resolver else max(1, req.top_k)

        if intent == QueryIntent.UNANSWERABLE or effective_top_k == 0:
            latency = round((time.perf_counter() - start) * 1000, 2)
            with self._lock:
                self.refusal_count += 1
                self.metrics.record(latency, 1.0)
                alerts = self._build_alerts()
            return QueryResponse(
                query=safe_query,
                answer=REFUSAL_STRING,
                is_refusal=True,
                citations=[],
                latency_ms=latency,
                confidence=1.0,
                citation_valid=True,
                faithfulness_score=1.0,
                faithfulness_backend="refusal",
                query_intent=intent.value,
                pii_redacted=pii_redacted,
                alerts=alerts,
            )

        # 4. Retrieve -> Rerank -> Generate -> OutputGuard sanitize
        raw = self.retriever.retrieve(safe_query, top_k=effective_top_k, mode=req.retrieval_mode)
        final = self.reranker.rerank(safe_query, raw) if req.use_reranker else raw
        answer, is_refused = self.generator.generate(safe_query, final)
        answer = OutputGuard.sanitize(answer)

        # 5. Citation verification, claim-level faithfulness, and calibrated confidence
        chunk_map = {c.chunk_id: c.text for c in final}
        v_res = CitationVerifier.verify(answer, set(chunk_map.keys()))

        if is_refused:
            faithfulness_score = 1.0
            faithfulness_backend = "refusal"
            citation_valid = True
            invalid_citations: List[str] = []
            uncited_claims: List[str] = []
            citations: List[CitationInfo] = []
            confidence = ConfidenceScorer.calculate(final, v_res, is_refusal=True)
            latency = round((time.perf_counter() - start) * 1000, 2)
            with self._lock:
                self.refusal_count += 1
                self.metrics.record(latency, confidence)
                alerts = self._build_alerts()
        else:
            f_rep = FaithfulnessJudge.evaluate_claims(answer, chunk_map, config=self.config)
            faithfulness_score = f_rep.score
            faithfulness_backend = f_rep.backend
            citation_valid = v_res.is_valid
            invalid_citations = v_res.invalid_ids
            uncited_claims = v_res.uncited_claims
            confidence = ConfidenceScorer.calculate(final, v_res, is_refusal=False)

            citations = []
            seen_cids = set()
            for cid in v_res.valid_ids:
                if cid in seen_cids:
                    continue
                seen_cids.add(cid)
                chunk = next((c for c in final if c.chunk_id == cid), None)
                if chunk:
                    supporting = TextHighlighter.find_supporting_sentence(chunk.text, safe_query, answer)
                    citations.append(
                        CitationInfo(
                            chunk_id=cid,
                            section_title=chunk.metadata.get("section_title", "General"),
                            file_name=chunk.metadata.get("file_name", "handbook.txt"),
                            page_number=chunk.metadata.get("page_number", 1),
                            text_snippet=chunk.text[:220],
                            full_text=chunk.text,
                            supporting_sentence=supporting,
                        )
                    )

            # 6. Record telemetry & evaluate production alert rules
            latency = round((time.perf_counter() - start) * 1000, 2)
            with self._lock:
                self.faithfulness_history.append(faithfulness_score)
                if not citation_valid or invalid_citations:
                    self.failed_citation_count += 1
                self.metrics.record(latency, confidence)
                alerts = self._build_alerts()

        return QueryResponse(
            query=safe_query,
            answer=answer,
            is_refusal=is_refused,
            citations=citations,
            latency_ms=latency,
            confidence=confidence,
            citation_valid=citation_valid,
            invalid_citations=invalid_citations,
            uncited_claims=uncited_claims,
            faithfulness_score=faithfulness_score,
            faithfulness_backend=faithfulness_backend,
            query_intent=intent.value,
            pii_redacted=pii_redacted,
            alerts=alerts,
        )

