"""Highlights search keywords, supporting sentences, and cited clauses in text snippets."""

import html
import re
from typing import List, Set

from rag_evals.retrieval.reranker import _word_stem, extract_content_terms


class TextHighlighter:
    """Applies ANSI terminal, Markdown, or XSS-safe HTML highlight markup to query terms and supporting spans."""

    @staticmethod
    def highlight_markdown(text: str, keywords: List[str]) -> str:
        for kw in keywords:
            if len(kw.strip()) > 2:
                pattern = re.compile(rf"\b({re.escape(kw)})\b", re.IGNORECASE)
                text = pattern.sub(r"**\g<1>**", text)
        return text

    @staticmethod
    def highlight_ansi(text: str, keywords: List[str]) -> str:
        for kw in keywords:
            if len(kw.strip()) > 2:
                pattern = re.compile(rf"\b({re.escape(kw)})\b", re.IGNORECASE)
                text = pattern.sub(r"\033[1;33m\g<1>\033[0m", text)
        return text

    @staticmethod
    def find_supporting_sentence(chunk_text: str, query: str, answer: str = "") -> str:
        """Select the sentence or table row inside chunk_text best aligned with the query and answer."""
        if not chunk_text.strip():
            return ""
        candidates = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", chunk_text) if len(s.strip()) >= 12]
        if not candidates:
            return chunk_text.strip()[:240]

        q_stems: Set[str] = {_word_stem(t) for t in extract_content_terms(query)}
        a_stems: Set[str] = {_word_stem(t) for t in extract_content_terms(re.sub(r"\[[^\]]+\]", "", answer))}
        # Weight query terms higher than generic answer words
        best_sent = candidates[0]
        best_score = -1.0
        for sent in candidates:
            if set(sent) <= {"|", "-", " "}:
                continue
            s_stems = {_word_stem(t) for t in extract_content_terms(sent)}
            q_ov = len(q_stems & s_stems)
            a_ov = len(a_stems & s_stems)
            score = q_ov * 2.0 + a_ov * 0.75 + (0.2 if "|" in sent else 0.0)
            if score > best_score:
                best_score = score
                best_sent = sent
        return best_sent

    @staticmethod
    def highlight_html(text: str, keywords: List[str], supporting_sentence: str = "") -> str:
        """Return XSS-safe HTML with optional supporting-sentence <mark> and keyword <strong> emphasis."""
        escaped_text = html.escape(text)
        escaped_support = html.escape(supporting_sentence.strip()) if supporting_sentence else ""

        def _bold_keywords(fragment: str) -> str:
            uniq = sorted({kw.strip() for kw in keywords if len(kw.strip()) > 2}, key=len, reverse=True)
            for kw in uniq:
                pat = re.compile(rf"\b({re.escape(html.escape(kw))})\b", re.IGNORECASE)
                fragment = pat.sub(r'<strong style="color:#1e3a8a;">\1</strong>', fragment)
            return fragment

        if escaped_support and escaped_support in escaped_text:
            before, after = escaped_text.split(escaped_support, 1)
            return (
                _bold_keywords(before)
                + f'<mark style="background-color:#fef08a;padding:2px 4px;border-radius:3px;">{_bold_keywords(escaped_support)}</mark>'
                + _bold_keywords(after)
            )
        return _bold_keywords(escaped_text)

