"""Claim-level faithfulness & citation-support judge (Gemini LLM-as-judge, NLI CrossEncoder, or strict entailment)."""

import json
import logging
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

from rag_evals.config import AppConfig, load_config
from rag_evals.generation.verifier import CitationVerifier
from rag_evals.retrieval.reranker import _word_stem, extract_content_terms

logger = logging.getLogger(__name__)

_NEGATION_TERMS: Set[str] = {
    "not", "no", "never", "none", "neither", "nor", "prohibited", "barred",
    "ineligible", "forbidden", "cannot", "can't", "won't", "doesn't", "don't",
    "without", "unless", "excluded", "disqualified",
}

_NUMBER_RE = re.compile(r"\$\d[\d,]*(?:\.\d+)?|\d+(?:\.\d+)?%|\b\d+(?:\.\d+)?\b")
_CLAUSE_REF_RE = re.compile(r"\b[a-z]{2,6}-\d+(?:\.\d+)?\b|\bclause\s+(?:[a-z]+-)?\d+\.\d+\b", re.I)


@dataclass
class ClaimVerdict:
    claim: str
    cited_ids: List[str]
    verdict: str  # SUPPORTED | UNSUPPORTED | CONTRADICTED | UNCITED | INVALID_CITATION
    score: float
    reason: str
    backend: str


@dataclass
class FaithfulnessReport:
    score: float
    backend: str
    claims: List[ClaimVerdict] = field(default_factory=list)
    supported_count: int = 0
    unsupported_count: int = 0


def _split_claims(answer: str) -> List[str]:
    """Split answer into atomic claim sentences while keeping trailing [chunk_id] brackets attached."""
    cleaned = answer.strip()
    if not cleaned:
        return []
    parts = re.split(r"(?<=\]\.)\s+(?=[A-Z\"'\(])|(?<=\])\s+(?=[A-Z\"'\(])|(?<=[.!?])(?!\s*\[)\s+(?=[A-Z\"'\(])", cleaned)
    return [p.strip() for p in parts if p.strip()]


def _extract_numbers(text: str) -> Set[str]:
    return {m.replace(",", "").lower() for m in _NUMBER_RE.findall(text)}


def _has_negation(text: str) -> bool:
    tokens = set(re.findall(r"[a-zA-Z']+", text.lower()))
    return bool(tokens & _NEGATION_TERMS)


class FaithfulnessJudge:
    """Evaluates whether every generated claim is strictly supported by its cited chunk(s)."""

    _nli_model = None
    _nli_attempted = False

    @classmethod
    def _load_nli(cls, model_name: str = "cross-encoder/nli-deberta-v3-small"):
        if cls._nli_attempted:
            return cls._nli_model
        cls._nli_attempted = True
        try:
            from sentence_transformers import CrossEncoder  # type: ignore
            cls._nli_model = CrossEncoder(model_name)
        except ImportError as exc:
            logger.debug("Optional NLI CrossEncoder unavailable (%s); falling back to strict entailment.", exc)
            cls._nli_model = None
        except Exception as exc:
            logger.warning("NLI CrossEncoder '%s' failed to load (%s); falling back to strict entailment.", model_name, exc)
            cls._nli_model = None
        return cls._nli_model

    @staticmethod
    def _strict_entailment_check(claim: str, evidence_text: str) -> Tuple[str, float, str]:
        """Verify claim against specific cited evidence using tokens, numbers, clause IDs, and negation polarity."""
        stripped_claim = re.sub(r"\[[^\]]+\]", "", claim).strip()
        stripped_claim = re.sub(r"^(?:according to university policy,?\s*|additionally,?\s*)", "", stripped_claim, flags=re.I)
        claim_terms = extract_content_terms(stripped_claim)
        if not claim_terms:
            return "SUPPORTED", 1.0, "No factual content terms to contradict."

        ev_lower = evidence_text.lower()
        ev_tokens = extract_content_terms(evidence_text)
        ev_stems = {_word_stem(t) for t in ev_tokens}
        ev_set = set(ev_tokens)

        # 1. Exact numeric / dollar / percentage verification
        claim_nums = _extract_numbers(stripped_claim)
        ev_nums = _extract_numbers(evidence_text)
        missing_nums = sorted(claim_nums - ev_nums)
        if missing_nums:
            return (
                "CONTRADICTED",
                0.0,
                f"Numeric value(s) {missing_nums} not present in cited chunk.",
            )

        # 2. Clause/course identifier verification
        claim_refs = {r.lower() for r in _CLAUSE_REF_RE.findall(stripped_claim)}
        missing_refs = [r for r in claim_refs if r not in ev_lower]
        if missing_refs:
            return (
                "UNSUPPORTED",
                0.0,
                f"Identifier(s) {missing_refs} absent from cited chunk.",
            )

        # 3. Lexical content support ratio (exact, stem, or shared 4-char morphological prefix for verbs/nouns)
        unique_claim = list(dict.fromkeys(claim_terms))
        def _term_supported(term: str) -> bool:
            if term in ev_set or _word_stem(term) in ev_stems:
                return True
            if len(term) >= 5:
                prefix = term[:4]
                if any(len(et) >= 5 and et.startswith(prefix) for et in ev_set):
                    return True
            return False

        matched = sum(1 for t in unique_claim if _term_supported(t))
        support_ratio = matched / len(unique_claim)

        # 4. Negation polarity check when claim shares substantial topic terms
        claim_neg = _has_negation(stripped_claim)
        ev_sents = [s.strip() for s in re.split(r"[\n.!?]+", evidence_text) if s.strip()]
        best_sent = ""
        best_overlap = -1
        for sent in ev_sents:
            stoks = {_word_stem(t) for t in extract_content_terms(sent)}
            ov = sum(1 for t in unique_claim if _word_stem(t) in stoks)
            if ov > best_overlap:
                best_overlap = ov
                best_sent = sent

        if best_sent and best_overlap >= max(2, int(len(unique_claim) * 0.4)):
            ev_neg = _has_negation(best_sent)
            if claim_neg != ev_neg and support_ratio >= 0.55:
                return (
                    "CONTRADICTED",
                    0.0,
                    f"Negation polarity mismatch against closest evidence sentence.",
                )

        if support_ratio >= 0.65:
            return "SUPPORTED", round(support_ratio, 4), f"Content overlap {support_ratio:.2f} with numbers/polarity consistent."
        return "UNSUPPORTED", round(support_ratio, 4), f"Insufficient content support ({support_ratio:.2f} < 0.65) in cited chunk."

    @staticmethod
    def _judge_claim_with_gemini(claim: str, evidence_text: str, config: AppConfig) -> Tuple[str, float, str]:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=config.gemini_api_key)
        prompt = (
            "You are a strict RAG faithfulness judge. Determine if the CLAIM is fully entailed by the CITED EVIDENCE ONLY.\n"
            "Check numbers, deadlines, exceptions, and negation carefully.\n"
            'Return JSON: {"verdict": "SUPPORTED" | "UNSUPPORTED" | "CONTRADICTED", "reason": "<short rationale>"}\n\n'
            f"CITED EVIDENCE:\n{evidence_text}\n\n"
            f"CLAIM:\n{claim}"
        )
        resp = client.models.generate_content(
            model=config.generation_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.0,
                response_mime_type="application/json",
            ),
        )
        payload = json.loads((resp.text or "{}").strip())
        verdict = str(payload.get("verdict", "UNSUPPORTED")).upper()
        if verdict not in {"SUPPORTED", "UNSUPPORTED", "CONTRADICTED"}:
            verdict = "UNSUPPORTED"
        score = 1.0 if verdict == "SUPPORTED" else 0.0
        return verdict, score, str(payload.get("reason", ""))

    @classmethod
    def evaluate_claims(
        cls,
        answer: str,
        chunk_map: Dict[str, str],
        config: AppConfig | None = None,
        use_llm: bool = True,
        use_nli: bool = True,
    ) -> FaithfulnessReport:
        """Evaluate each claim specifically against the chunk ID(s) it cites."""
        cfg = config or load_config()
        if not answer.strip():
            return FaithfulnessReport(score=0.0, backend="empty")
        if "I do not have sufficient information" in answer:
            return FaithfulnessReport(score=1.0, backend="refusal", supported_count=1)

        claims = _split_claims(answer)
        if not claims:
            return FaithfulnessReport(score=1.0, backend="empty")

        nli = cls._load_nli() if (use_nli and not (use_llm and cfg.has_api_key)) else None
        backend = "gemini_judge" if (use_llm and cfg.has_api_key) else ("nli_cross_encoder" if nli is not None else "strict_entailment")

        verdicts: List[ClaimVerdict] = []
        supported_count = 0

        for claim in claims:
            cited_ids = CitationVerifier.extract_citations(claim)
            if not cited_ids:
                verdicts.append(ClaimVerdict(claim, [], "UNCITED", 0.0, "Claim lacks an inline [chunk_id] citation.", backend))
                continue

            missing_ids = [cid for cid in cited_ids if cid not in chunk_map]
            if missing_ids:
                verdicts.append(
                    ClaimVerdict(
                        claim,
                        cited_ids,
                        "INVALID_CITATION",
                        0.0,
                        f"Cited chunk ID(s) {missing_ids} were not retrieved.",
                        backend,
                    )
                )
                continue

            # Judge strictly against the chunk(s) cited by THIS claim
            evidence = "\n\n".join(chunk_map[cid] for cid in cited_ids)
            clean_claim = re.sub(r"\[[^\]]+\]", "", claim).strip()

            verdict_str, score, reason = "UNSUPPORTED", 0.0, ""
            if backend == "gemini_judge":
                try:
                    verdict_str, score, reason = cls._judge_claim_with_gemini(clean_claim, evidence, cfg)
                except Exception as e:
                    logger.warning("Gemini faithfulness judge failed (%s); falling back to strict entailment.", e)
                    verdict_str, score, reason = cls._strict_entailment_check(claim, evidence)
                    reason = f"[fallback after LLM error: {e}] {reason}"
            elif backend == "nli_cross_encoder" and nli is not None:
                logits = nli.predict([(evidence, clean_claim)])[0]
                # Cross-encoder NLI order: [contradiction, entailment, neutral]
                labels = ["CONTRADICTED", "SUPPORTED", "UNSUPPORTED"]
                best_idx = int(max(range(len(logits)), key=lambda i: logits[i]))
                verdict_str = labels[best_idx]
                score = 1.0 if verdict_str == "SUPPORTED" else 0.0
                reason = f"NLI CrossEncoder predicted {verdict_str}."
            else:
                verdict_str, score, reason = cls._strict_entailment_check(claim, evidence)

            if verdict_str == "SUPPORTED":
                supported_count += 1
            verdicts.append(ClaimVerdict(claim, cited_ids, verdict_str, score, reason, backend))

        overall = round(supported_count / len(claims), 4)
        return FaithfulnessReport(
            score=overall,
            backend=backend,
            claims=verdicts,
            supported_count=supported_count,
            unsupported_count=len(claims) - supported_count,
        )

    @classmethod
    def evaluate_faithfulness(
        cls,
        answer: str,
        retrieved_texts: List[str],
        chunk_map: Optional[Dict[str, str]] = None,
    ) -> float:
        """Backward-compatible faithfulness scorer (uses per-cited-chunk judging whenever chunk_map is provided)."""
        if chunk_map is not None:
            return cls.evaluate_claims(answer, chunk_map).score

        if not answer.strip():
            return 0.0
        if "I do not have sufficient information" in answer:
            return 1.0

        claims = _split_claims(answer)
        if not claims:
            return 1.0

        supported = 0
        for claim in claims:
            # Verify claim against the best individual retrieved chunk rather than pooled soup
            best_verdict = "UNSUPPORTED"
            for txt in retrieved_texts:
                v, _, _ = cls._strict_entailment_check(claim, txt)
                if v == "SUPPORTED":
                    best_verdict = "SUPPORTED"
                    break
            if best_verdict == "SUPPORTED":
                supported += 1
        return round(supported / len(claims), 4)

