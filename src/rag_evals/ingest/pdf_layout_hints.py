"""Heuristic PDF layout feature detector."""

import re
from collections import Counter
from typing import List, Set, Tuple


class LayoutHintExtractor:
    """Identifies headings, numbered rules, banners, and table lines during extraction."""

    _HEADING_RE = re.compile(
        r"^(?:"
        r"(?:SECTION|Section|CHAPTER|Chapter|RULE|Rule|ARTICLE|Article|CLAUSE|Clause|POLICY|Policy|APPENDIX|Appendix|PART|Part)\s+(?:[A-Z]+-)?\d+\b"
        r"|(?:SECTION|Section|CHAPTER|Chapter|ARTICLE|Article|PART|Part)\s+[IVXLCDM]+\b"
        r"|(?:COURSE|Course)\s+[A-Z]{2,6}\d{2,4}\b"
        r"|[A-Z]{2,6}[-\s]?\d{2,4}\s*(?:[-–:]|$)"
        r"|\d+\.\d+\s+[A-Z]"
        r")"
    )
    _PAGE_BANNER_RE = re.compile(
        r"^(?:page\s+\d+(?:\s+of\s+\d+)?|\d+\s*/\s*\d+)$",
        re.I,
    )

    @staticmethod
    def is_heading(line: str) -> bool:
        s = line.strip()
        if not s or len(s) > 100 or "|" in s:
            return False
        if LayoutHintExtractor._HEADING_RE.match(s):
            return True
        alpha_chars = [c for c in s if c.isalpha()]
        return len(alpha_chars) >= 3 and s.isupper()

    @staticmethod
    def is_bullet(line: str) -> bool:
        return bool(re.match(r"^\s*(?:[-*•]|\(?\d+\)|[a-z]\))\s+", line))

    @staticmethod
    def is_page_banner(line: str) -> bool:
        s = line.strip()
        if not s:
            return False
        if LayoutHintExtractor._PAGE_BANNER_RE.match(s):
            return True
        return bool(re.search(r"\bpage\s+\d+\s+of\s+\d+\b", s, re.I)) and len(s) <= 120

    @staticmethod
    def _normalize_banner(line: str) -> str:
        s = re.sub(r"\s+", " ", line.strip().lower())
        return re.sub(r"\d+", "<n>", s)

    @classmethod
    def detect_repeated_banners(
        cls, pages_lines: List[List[str]], min_ratio: float = 0.5
    ) -> Tuple[Set[str], Set[str]]:
        """Identify normalized running headers/footers repeated across pages."""
        if len(pages_lines) < 3:
            return set(), set()

        header_counts: Counter = Counter()
        footer_counts: Counter = Counter()

        for lines in pages_lines:
            non_empty = [ln.strip() for ln in lines if ln.strip()]
            if not non_empty:
                continue
            for ln in non_empty[:2]:
                header_counts[cls._normalize_banner(ln)] += 1
            for ln in non_empty[-2:]:
                footer_counts[cls._normalize_banner(ln)] += 1

        threshold = max(3, int(len(pages_lines) * min_ratio))
        headers = {k for k, v in header_counts.items() if v >= threshold and len(k) > 4}
        footers = {k for k, v in footer_counts.items() if v >= threshold and len(k) > 4}
        return headers, footers

    @classmethod
    def strip_headers_footers(cls, pages_lines: List[List[str]]) -> List[List[str]]:
        """Remove repeated running headers/footers and page-number banners from PDF pages."""
        headers, footers = cls.detect_repeated_banners(pages_lines)
        cleaned_pages: List[List[str]] = []

        for lines in pages_lines:
            out: List[str] = []
            non_empty_indices = [i for i, ln in enumerate(lines) if ln.strip()]
            top_idxs = set(non_empty_indices[:2])
            bot_idxs = set(non_empty_indices[-2:])

            for idx, ln in enumerate(lines):
                norm = cls._normalize_banner(ln)
                if idx in top_idxs and (norm in headers or cls.is_page_banner(ln)):
                    continue
                if idx in bot_idxs and (norm in footers or cls.is_page_banner(ln)):
                    continue
                if cls.is_page_banner(ln) and (idx <= 2 or idx >= len(lines) - 3):
                    continue
                out.append(ln)
            cleaned_pages.append(out)
        return cleaned_pages

