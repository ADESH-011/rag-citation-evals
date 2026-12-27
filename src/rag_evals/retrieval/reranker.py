"""Cross-encoder relevance reranker supporting neural Sentence-Transformers or IDF/proximity cross-pair scoring."""

import logging
import math
import re
from typing import Dict, List, Optional, Set

from rag_evals.config import AppConfig, load_config
from rag_evals.retrieval.hybrid import RetrievedChunk
from rag_evals.retrieval.score_normalizer import ScoreNormalizer

logger = logging.getLogger(__name__)

_STOPWORDS: Set[str] = {
    "a", "an", "and", "any", "are", "as", "at", "be", "been", "being", "before",
    "between", "both", "by", "can", "could", "did", "do", "does", "during", "each",
    "for", "from", "had", "has", "have", "how", "if", "in", "into", "is", "it",
    "its", "many", "may", "might", "more", "most", "much", "must", "no", "not",
    "of", "on", "or", "other", "over", "per", "shall", "should", "such", "than",
    "that", "the", "their", "them", "then", "there", "these", "they", "this",
    "those", "through", "to", "under", "up", "upon", "vs", "versus", "was", "were",
    "what", "when", "where", "which", "while", "who", "whom", "whose", "why",
    "will", "with", "within", "without", "would", "according", "based", "apply",
    "applies", "about", "after", "also", "all", "only", "own",
}

_TOKEN_RE = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_\-\.\$%]*")


def extract_content_terms(text: str) -> List[str]:
    """Extract normalized non-stopword content tokens preserving numbers, dollars, and course/clause IDs."""
    tokens = []
    for raw in _TOKEN_RE.findall(text.lower()):
        cleaned = raw.strip(".-_")
        if not cleaned:
            continue
        if cleaned in _STOPWORDS:
            continue
        if len(cleaned) <= 1 and not cleaned.isdigit():
            continue
        tokens.append(cleaned)
    return tokens


def _word_stem(tok: str) -> str:
    """Lightweight suffix normalizer for plural/tense alignment in offline scoring."""
    if len(tok) > 5 and tok.endswith("ies"):
        return tok[:-3] + "y"
    if len(tok) > 5 and tok.endswith("ing"):
        return tok[:-3]
    if len(tok) > 4 and tok.endswith("ed"):
        return tok[:-2]
    if len(tok) > 3 and tok.endswith("s") and not tok.endswith("ss"):
        return tok[:-1]
    return tok


class CrossEncoderReranker:
    """Reranks retrieved chunks via neural CrossEncoder or calibrated multi-signal lexical cross scoring."""

    def __init__(
        self,
        top_n: int = 5,
        config: AppConfig | None = None,
        idf_map: Optional[Dict[str, float]] = None,
    ):
        self.top_n = top_n
        self.config = config or load_config()
        self.idf_map: Dict[str, float] = idf_map or {}
        self._cross_encoder = None
        self.resolved_backend: str = "lexical_cross"

        pref = (self.config.reranker_backend or "auto").lower()
        if pref in ("auto", "sentence_transformers"):
            try:
                from sentence_transformers import CrossEncoder  # type: ignore
                self._cross_encoder = CrossEncoder(self.config.reranker_model)
                self.resolved_backend = "sentence_transformers"
            except ImportError as exc:
                logger.debug("Optional CrossEncoder unavailable (%s); falling back to lexical_cross.", exc)
                self._cross_encoder = None
            except Exception as exc:
                logger.warning("CrossEncoder '%s' failed to load (%s); falling back to lexical_cross.", self.config.reranker_model, exc)
                self._cross_encoder = None

    @staticmethod
    def _candidate_idf(q_terms: List[str], chunks: List[RetrievedChunk]) -> Dict[str, float]:
        n = len(chunks)
        doc_sets = [set(extract_content_terms(c.text)) for c in chunks]
        idf: Dict[str, float] = {}
        for term in set(q_terms):
            df = sum(1 for ds in doc_sets if term in ds or _word_stem(term) in {_word_stem(t) for t in ds})
            idf[term] = math.log(1.0 + (n + 1.0) / (df + 0.5))
        return idf

    def _pair_features(self, query: str, text: str, idf: Dict[str, float]) -> float:
        q_terms = extract_content_terms(query)
        if not q_terms:
            return 0.0

        text_lower = text.lower()
        t_tokens = extract_content_terms(text)
        t_set = set(t_tokens)
        t_stems = {_word_stem(t) for t in t_tokens}

        # 1. IDF-weighted exact/stem term recall
        total_w = 0.0
        matched_w = 0.0
        matched_terms: Set[str] = set()
        for qt in set(q_terms):
            w = idf.get(qt, 1.0)
            total_w += w
            if qt in t_set or _word_stem(qt) in t_stems:
                matched_w += w
                matched_terms.add(qt)
        idf_recall = (matched_w / total_w) if total_w > 0 else 0.0

        # 2. Bigram/phrase match over content terms
        bigrams = [f"{q_terms[i]} {q_terms[i+1]}" for i in range(len(q_terms) - 1)]
        if bigrams:
            bg_hits = sum(1 for bg in bigrams if bg in text_lower)
            bigram_score = bg_hits / len(bigrams)
        else:
            bigram_score = idf_recall

        # 3. High-signal identifier & numeric exact match (e.g., cs410, 3.75, $125, table 7.1, reg-7.4)
        identifiers = [
            t for t in set(q_terms)
            if any(ch.isdigit() for ch in t) or t.startswith("$") or t in {"table", "clause"}
        ]
        if identifiers:
            id_hits = sum(1 for ident in identifiers if ident in text_lower)
            id_score = id_hits / len(identifiers)
        else:
            id_score = idf_recall

        # 4. Sentence/row proximity density
        segments = [s.strip() for s in re.split(r"[\n.!?]+", text_lower) if s.strip()]
        best_seg_ratio = 0.0
        unique_q = set(q_terms)
        for seg in segments:
            seg_tokens = set(extract_content_terms(seg))
            seg_stems = {_word_stem(t) for t in seg_tokens}
            hits = sum(1 for qt in unique_q if qt in seg_tokens or _word_stem(qt) in seg_stems)
            ratio = hits / len(unique_q)
            if ratio > best_seg_ratio:
                best_seg_ratio = ratio

        return round(
            0.45 * idf_recall + 0.15 * bigram_score + 0.20 * id_score + 0.20 * best_seg_ratio,
            4,
        )

    def score_pair(self, query: str, text: str) -> float:
        """Compute cross-pair relevance score for a single (query, passage) pair."""
        if self._cross_encoder is not None:
            raw = float(self._cross_encoder.predict([(query, text)])[0])
            return 1.0 / (1.0 + math.exp(-raw))
        idf = self.idf_map or {t: 1.0 for t in extract_content_terms(query)}
        return self._pair_features(query, text, idf)

    def rerank(self, query: str, chunks: List[RetrievedChunk]) -> List[RetrievedChunk]:
        if not chunks:
            return []

        if self._cross_encoder is not None:
            pairs = [(query, c.text) for c in chunks]
            raw_scores = [float(s) for s in self._cross_encoder.predict(pairs)]
            scored_chunks = [(c, 1.0 / (1.0 + math.exp(-s))) for c, s in zip(chunks, raw_scores)]
        else:
            q_terms = extract_content_terms(query)
            idf = self.idf_map if self.idf_map else self._candidate_idf(q_terms, chunks)
            max_base = max((c.score for c in chunks), default=0.0)
            scored_chunks = []
            for chunk in chunks:
                base_s = (chunk.score / max_base) if max_base > 0 else 1.0
                base_s = max(0.0, min(1.0, base_s))
                pair_s = self._pair_features(query, chunk.text, idf)
                blended = 0.35 * base_s + 0.65 * pair_s
                chunk.metadata["retrieval_score"] = round(chunk.score, 4)
                chunk.metadata["rerank_pair_score"] = pair_s
                scored_chunks.append((chunk, blended))

        scored_chunks.sort(key=lambda x: x[1], reverse=True)
        final_list: List[RetrievedChunk] = []
        for new_rank, (chunk, score) in enumerate(scored_chunks[: self.top_n], start=1):
            chunk.rank = new_rank
            chunk.score = round(score, 4)
            final_list.append(chunk)
        return final_list

