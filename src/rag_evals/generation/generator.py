"""Generates cited answers with Gemini API or calibrated offline refusal and extractive grounding."""

import json
import logging
import math
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from rag_evals.config import AppConfig, load_config
from rag_evals.index.embedder import LocalLSAEmbedder
from rag_evals.retrieval.hybrid import RetrievedChunk
from rag_evals.retrieval.reranker import _word_stem, extract_content_terms

logger = logging.getLogger(__name__)

REFUSAL_STRING = "I do not have sufficient information in the provided documents to answer this question."

SYSTEM_PROMPT = """You are an academic regulations assistant. Answer questions truthfully and strictly using ONLY the provided numbered document chunks.

CRITICAL CITATION RULES:
1. Every factual statement or claim MUST be immediately followed by the chunk citation format [chunk_id].
2. If the user question cannot be fully answered from the provided chunks, output EXACTLY:
"I do not have sufficient information in the provided documents to answer this question."
3. Do NOT make up any citations or use external knowledge.
"""

# Words that frame questions rather than identify a specific policy entity/topic.
_QUESTION_FRAME_TERMS = {
    "student", "students", "university", "northbridge", "campus", "policy",
    "policies", "rule", "rules", "procedure", "official", "current", "exact",
    "required", "minimum", "maximum", "number", "total", "allowed", "percent",
    "percentage", "rate", "amount", "fee", "fees", "cost", "penalty", "penalties",
    "limit", "limits", "deadline", "date", "days", "weeks", "months", "years",
    "hours", "term", "semester", "academic", "fall", "spring", "summer", "ay",
    "2026", "2027", "undergraduate", "graduate", "department", "office", "course",
    "courses", "grade", "grades", "gpa", "credit", "credits", "table", "clause",
    "section", "difference", "differs", "compare", "happen", "happens", "affect",
    "receive", "qualify", "qualifies", "eligible", "eligibility", "offer", "offers",
    "provide", "provided", "mean", "value", "score", "cutoff", "range", "type",
    "tier", "tiers", "name", "brand", "model", "specific", "mandatory", "submit",
    "petition", "request", "take", "earn", "earns", "work", "pay", "time", "long",
    "far", "prior", "advance", "next", "first", "second", "single", "distinct",
    "simultaneously", "does", "may", "can", "will", "should", "must",
}


class GroundedGenerator:
    def __init__(self, config: AppConfig | None = None):
        self.config = config or load_config()
        self._idf_map: Dict[str, float] = {}
        self._max_idf: float = 4.5
        self._lsa: Optional[LocalLSAEmbedder] = None
        self._load_calibration_stats()

    def _load_calibration_stats(self) -> None:
        bm25_path = self.config.index_dir / "bm25.json"
        if bm25_path.is_file():
            try:
                data = json.loads(bm25_path.read_text(encoding="utf-8"))
                self._idf_map = data.get("idf", {})
                if self._idf_map:
                    self._max_idf = max(self._idf_map.values())
            except Exception as exc:
                logger.warning("Failed to load BM25 IDF stats from %s (%s).", bm25_path, exc)
                self._idf_map = {}

        lsa_path = self.config.index_dir / "lsa_embedder.joblib"
        if lsa_path.is_file():
            try:
                self._lsa = LocalLSAEmbedder.load(lsa_path)
            except Exception as exc:
                logger.warning("Failed to load LSA embedder from %s (%s).", lsa_path, exc)
                self._lsa = None

    def format_context(self, chunks: List[RetrievedChunk]) -> str:
        formatted = []
        for c in chunks:
            formatted.append(f"--- BEGIN CHUNK [{c.chunk_id}] ---\n{c.text}\n--- END CHUNK [{c.chunk_id}] ---")
        return "\n\n".join(formatted)

    def _term_idf(self, term: str) -> float:
        if term in self._idf_map:
            return self._idf_map[term]
        # Sub-parts of hyphenated/dotted tokens
        for part in re.split(r"[-_./]", term):
            if part in self._idf_map:
                return self._idf_map[part]
        # Out-of-vocabulary term receives maximum specificity weight (strongly penalizes missing novel entities)
        return self._max_idf * 1.15 if self._idf_map else 2.5

    def compute_answerability_signals(
        self, question: str, chunks: List[RetrievedChunk]
    ) -> Dict[str, float]:
        """Compute corpus-general IDF coverage, OOV ratio, and TF-IDF cosine alignment for refusal gating."""
        if not chunks:
            return {"idf_coverage": 0.0, "oov_ratio": 1.0, "max_tfidf_cosine": 0.0, "top_chunk_coverage": 0.0}

        q_terms = list(dict.fromkeys(extract_content_terms(question)))
        if not q_terms:
            return {"idf_coverage": 0.0, "oov_ratio": 1.0, "max_tfidf_cosine": 0.0, "top_chunk_coverage": 0.0}

        # Filter generic framing terms only if at least one distinctive topic term remains
        specific_terms = [t for t in q_terms if t not in _QUESTION_FRAME_TERMS]
        eval_terms = specific_terms if specific_terms else q_terms

        combined_tokens: set = set()
        combined_stems: set = set()
        for c in chunks:
            toks = extract_content_terms(c.text)
            combined_tokens.update(toks)
            combined_stems.update(_word_stem(t) for t in toks)

        top_toks = extract_content_terms(chunks[0].text)
        top_set = set(top_toks)
        top_stems = {_word_stem(t) for t in top_toks}

        total_w = 0.0
        matched_w = 0.0
        top_matched_w = 0.0
        oov_count = 0

        for term in eval_terms:
            w = self._term_idf(term)
            total_w += w
            stem = _word_stem(term)
            in_corpus = (term in self._idf_map) or any(p in self._idf_map for p in re.split(r"[-_./]", term))
            if self._idf_map and not in_corpus:
                oov_count += 1
            if term in combined_tokens or stem in combined_stems:
                matched_w += w
            if term in top_set or stem in top_stems:
                top_matched_w += w

        idf_coverage = (matched_w / total_w) if total_w > 0 else 0.0
        top_chunk_coverage = (top_matched_w / total_w) if total_w > 0 else 0.0
        oov_ratio = oov_count / len(eval_terms)

        max_cos = 0.0
        if self._lsa is not None and self._lsa.fitted:
            max_cos = max(self._lsa.tfidf_cosine(question, c.text) for c in chunks)

        return {
            "idf_coverage": round(idf_coverage, 4),
            "top_chunk_coverage": round(top_chunk_coverage, 4),
            "oov_ratio": round(oov_ratio, 4),
            "max_tfidf_cosine": round(max_cos, 4),
        }

    def should_refuse(self, question: str, chunks: List[RetrievedChunk]) -> Tuple[bool, Dict[str, float]]:
        signals = self.compute_answerability_signals(question, chunks)
        if not chunks:
            return True, signals

        low_coverage = signals["idf_coverage"] < self.config.refusal_min_idf_coverage
        low_cosine = (
            self._lsa is not None
            and signals["max_tfidf_cosine"] < self.config.refusal_min_tfidf_cosine
        )
        # Refuse when lexical specificity coverage is insufficient OR semantic alignment is below calibrated floor
        refuse = low_coverage or (low_cosine and signals["idf_coverage"] < min(0.85, self.config.refusal_min_idf_coverage + 0.18))
        return refuse, signals

    def generate(self, question: str, chunks: List[RetrievedChunk]) -> Tuple[str, bool]:
        if not chunks:
            return REFUSAL_STRING, True

        context_str = self.format_context(chunks)
        user_prompt = f"Context Documents:\n{context_str}\n\nQuestion: {question}\n\nAnswer:"

        if self.config.has_api_key:
            try:
                from google import genai
                from google.genai import types

                client = genai.Client(api_key=self.config.gemini_api_key)
                response = client.models.generate_content(
                    model=self.config.generation_model,
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.0,
                    ),
                )
                answer = (response.text or "").strip()
                is_refused = REFUSAL_STRING in answer
                return answer, is_refused
            except Exception as e:
                logger.warning("Gemini generation failed (%s); falling back to calibrated offline synthesis.", e)

        return self._mock_generate(question, chunks)

    def _select_best_snippet(self, question: str, text: str) -> str:
        q_terms = set(extract_content_terms(question))
        q_stems = {_word_stem(t) for t in q_terms}
        candidates = [ln.strip() for ln in re.split(r"(?<=[.!?])\s+|\n+", text) if len(ln.strip()) >= 20]
        if not candidates:
            return text[:180].strip()

        def score_line(line: str) -> float:
            toks = set(extract_content_terms(line))
            stems = {_word_stem(t) for t in toks}
            matched = [qt for qt in q_terms if qt in toks or _word_stem(qt) in stems]
            w_sum = sum(self._term_idf(qt) for qt in matched)
            return w_sum + (0.25 if "|" in line and "---" not in line else 0.0)

        best = max(candidates, key=score_line)
        return best[:220].strip()

    def _mock_generate(self, question: str, chunks: List[RetrievedChunk]) -> Tuple[str, bool]:
        should_ref, _ = self.should_refuse(question, chunks)
        if should_ref:
            return REFUSAL_STRING, True

        best_chunk = chunks[0]
        primary_snippet = self._select_best_snippet(question, best_chunk.text).rstrip(". ")
        parts = [f"According to university policy, {primary_snippet} [{best_chunk.chunk_id}]."]

        # For multi-hop / cross-doc queries, cite a second chunk when it covers additional query terms
        if len(chunks) > 1:
            q_terms = set(extract_content_terms(question))
            c1_stems = {_word_stem(t) for t in extract_content_terms(best_chunk.text)}
            uncovered = {qt for qt in q_terms if _word_stem(qt) not in c1_stems and qt not in _QUESTION_FRAME_TERMS}
            if uncovered:
                for cand in chunks[1:4]:
                    cand_stems = {_word_stem(t) for t in extract_content_terms(cand.text)}
                    if any(_word_stem(u) in cand_stems for u in uncovered):
                        sec_snippet = self._select_best_snippet(question, cand.text).rstrip(". ")
                        parts.append(f"Additionally, {sec_snippet} [{cand.chunk_id}].")
                        break

        return " ".join(parts), False


# Compatibility alias
RAGGenerator = GroundedGenerator

