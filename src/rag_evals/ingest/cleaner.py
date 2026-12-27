"""Text cleaning, whitespace normalization, and section header extraction."""

import re
from rag_evals.ingest.pdf_layout_hints import LayoutHintExtractor


class TextCleaner:
    @staticmethod
    def clean(text: str) -> str:
        # Strip trailing/leading space, unify line breaks and form feeds
        text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\x0c", "\n")
        # Replace multiple horizontal spaces/tabs with single space
        text = re.sub(r"[ \t]+", " ", text)
        # Remove whitespace adjacent to newlines
        text = re.sub(r" ?\n ?", "\n", text)
        # Collapse 3+ newlines to 2 newlines
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

    @staticmethod
    def extract_section_title(text: str) -> str:
        """Extract the most prominent section or clause header from passage text."""
        # Check for SECTION X: TITLE
        match = re.search(r"SECTION\s+\d+[^\n]*", text, re.I)
        if match:
            return match.group(0).strip(" =#")
        # Check for Clause X.Y or Clause PREFIX-X.Y
        match_clause = re.search(r"Clause\s+(?:[A-Z]+-)?\d+\.\d+\s*[-–:]\s*[^\n]+", text, re.I)
        if match_clause:
            return match_clause.group(0).strip(" =#")
        # Check for Chapter / Article / Policy / Course title lines
        match_policy = re.search(
            r"^(?:CHAPTER|ARTICLE|POLICY|APPENDIX|CS\d{3}|[A-Z]{2,5}-\d{3})\b[^\n]+",
            text,
            re.MULTILINE | re.I,
        )
        if match_policy:
            return match_policy.group(0).strip(" =#")
        # Fallback to markdown header
        match_md = re.search(r"^#{1,4}\s+([^\n]+)", text, re.MULTILINE)
        if match_md:
            return match_md.group(1).strip()
        # Fallback to PDF layout heading detection
        for line in text.splitlines():
            if LayoutHintExtractor.is_heading(line):
                return line.strip(" =#")
        return "General Regulations"

