"""Preserves Markdown and PDF tabular data structures during ingestion."""

import re
from typing import List


class TableParser:
    """Detects tabular blocks and keeps table rows together across chunk boundaries."""

    _COL_SPLIT_RE = re.compile(r"\s{2,}")
    _CELL_SPAN_RE = re.compile(r"\S+(?: \S+)*")

    @staticmethod
    def extract_tables(markdown_text: str) -> List[str]:
        table_pattern = r"(?:^\|.*?\|$\n?)+"
        tables = re.findall(table_pattern, markdown_text, re.MULTILINE)
        return [t.strip() for t in tables if "|" in t]

    @staticmethod
    def is_table_row(line: str) -> bool:
        line = line.strip()
        return line.startswith("|") and line.endswith("|") and line.count("|") >= 2

    @classmethod
    def split_aligned_columns(cls, line: str) -> List[str]:
        stripped = line.strip()
        if not stripped:
            return []
        return [c.strip() for c in cls._COL_SPLIT_RE.split(stripped) if c.strip()]

    @classmethod
    def _column_spans(cls, line: str) -> List[tuple]:
        return [(m.start(), m.group(0).strip()) for m in cls._CELL_SPAN_RE.finditer(line)]

    @staticmethod
    def _nearest_col(pos: int, col_starts: List[int]) -> int:
        best_idx = 0
        for idx, start in enumerate(col_starts):
            if pos >= start - 4:
                best_idx = idx
        return best_idx

    @classmethod
    def normalize_pdf_tables(cls, text: str) -> str:
        """Convert contiguous space-aligned PDF table blocks (including single blank spacers and wrapped cells) into pipe Markdown tables."""
        lines = text.split("\n")
        out: List[str] = []
        i = 0

        while i < len(lines):
            stripped = lines[i].strip()
            if cls.is_table_row(stripped):
                out.append(stripped)
                i += 1
                continue

            hdr_spans = cls._column_spans(lines[i])
            if len(hdr_spans) >= 3 and not stripped.startswith(("-", "*")):
                col_starts = [s[0] for s in hdr_spans]
                n_cols = len(col_starts)
                rows: List[List[str]] = [[s[1] for s in hdr_spans]]
                j = i + 1

                # Absorb any immediate wrapped lines of the header row (no blank gap)
                while j < len(lines) and lines[j].strip():
                    hwrap = cls._column_spans(lines[j])
                    if hwrap and hwrap[0][0] <= col_starts[-1] + 20:
                        for pos, val in hwrap:
                            cidx = cls._nearest_col(pos, col_starts)
                            rows[0][cidx] = f"{rows[0][cidx]} {val}".strip()
                        j += 1
                    else:
                        break

                saw_data_row = False
                while j < len(lines):
                    # Rows in layout PDFs are separated by a single blank line;
                    # consecutive non-blank lines belong to the current row (cell wrap).
                    if not lines[j].strip():
                        if j + 1 < len(lines) and lines[j + 1].strip():
                            cand = lines[j + 1]
                            spans = cls._column_spans(cand)
                            if len(spans) >= 2 and spans[0][0] <= col_starts[0] + 6:
                                row = [""] * n_cols
                                for pos, val in spans:
                                    cidx = cls._nearest_col(pos, col_starts)
                                    row[cidx] = f"{row[cidx]} {val}".strip()
                                rows.append(row)
                                saw_data_row = True
                                j += 2
                                continue
                        break
                    elif saw_data_row:
                        spans = cls._column_spans(lines[j])
                        if spans and spans[0][0] >= col_starts[0] - 2:
                            for pos, val in spans:
                                cidx = cls._nearest_col(pos, col_starts)
                                rows[-1][cidx] = f"{rows[-1][cidx]} {val}".strip()
                            j += 1
                            continue
                        break
                    else:
                        # Handle tight tables with no blank line between rows
                        spans = cls._column_spans(lines[j])
                        if len(spans) >= 2 and spans[0][0] <= col_starts[0] + 6:
                            row = [""] * n_cols
                            for pos, val in spans:
                                cidx = cls._nearest_col(pos, col_starts)
                                row[cidx] = f"{row[cidx]} {val}".strip()
                            rows.append(row)
                            j += 1
                            continue
                        break

                if len(rows) >= 2:
                    out.append("| " + " | ".join(rows[0]) + " |")
                    out.append("| " + " | ".join(["---"] * n_cols) + " |")
                    for r in rows[1:]:
                        out.append("| " + " | ".join(r) + " |")
                    i = j
                    continue

            out.append(lines[i])
            i += 1

        return "\n".join(out)

