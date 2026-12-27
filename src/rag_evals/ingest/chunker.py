"""Token-aware, layout- and table-preserving chunker with citation metadata."""

import hashlib
import re
from dataclasses import dataclass, field
from typing import List, Dict, Any
from rag_evals.ingest.loader import Document
from rag_evals.ingest.cleaner import TextCleaner
from rag_evals.ingest.pdf_layout_hints import LayoutHintExtractor
from rag_evals.ingest.table_parser import TableParser


@dataclass
class Chunk:
    chunk_id: str
    text: str
    token_count: int
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def section_title(self) -> str:
        return self.metadata.get("section_title", "Unknown Section")

    @property
    def page_number(self) -> int:
        return self.metadata.get("page_number", 1)

    @property
    def file_name(self) -> str:
        return self.metadata.get("file_name", "")


class Chunker:
    def __init__(self, target_chunk_tokens: int = 450, overlap_tokens: int = 50):
        self.target_tokens = target_chunk_tokens
        self.overlap = overlap_tokens

    @staticmethod
    def _approx_token_count(text: str) -> int:
        # Standard heuristic: 1 word ~= 1.3 tokens
        return max(1, int(len(text.split()) * 1.3))

    @staticmethod
    def _make_file_prefix(file_name: str) -> str:
        safe = re.sub(r"[^a-zA-Z0-9._-]", "_", file_name or "doc")
        if len(safe) <= 12:
            return safe
        short_hash = hashlib.md5(file_name.encode("utf-8")).hexdigest()[:4]
        return f"{safe[:10]}_{short_hash}"

    @staticmethod
    def _split_blocks(cleaned_text: str) -> List[str]:
        """Group cleaned text into logical paragraphs, headings, and atomic tables."""
        lines = cleaned_text.splitlines()
        blocks: List[str] = []
        buf: List[str] = []
        i = 0

        def flush_buf():
            if buf:
                joined = "\n".join(buf).strip()
                if joined:
                    blocks.append(joined)
                buf.clear()

        while i < len(lines):
            line = lines[i].strip()
            if not line:
                flush_buf()
                i += 1
                continue

            # Keep Markdown/PDF tables intact as atomic blocks
            if TableParser.is_table_row(line):
                flush_buf()
                table_lines = []
                while i < len(lines) and TableParser.is_table_row(lines[i].strip()):
                    table_lines.append(lines[i].strip())
                    i += 1
                blocks.append("\n".join(table_lines))
                continue

            # Start a fresh block at structural headings while keeping preceding context separate
            if LayoutHintExtractor.is_heading(line) and buf:
                flush_buf()
                buf.append(line)
                i += 1
                continue

            buf.append(line)
            i += 1

        flush_buf()

        # Attach isolated short headings to the immediately following block
        merged: List[str] = []
        idx = 0
        while idx < len(blocks):
            blk = blocks[idx]
            is_short_heading = (
                "\n" not in blk
                and LayoutHintExtractor.is_heading(blk)
                and idx + 1 < len(blocks)
            )
            if is_short_heading:
                merged.append(f"{blk}\n{blocks[idx + 1]}")
                idx += 2
            else:
                merged.append(blk)
                idx += 1
        return merged

    def _build_metadata(
        self, doc: Document, section: str, chunk_idx: int
    ) -> Dict[str, Any]:
        meta: Dict[str, Any] = {
            "file_name": doc.file_name,
            "page_number": doc.page_number,
            "section_title": section,
            "chunk_index": chunk_idx,
        }
        for key in ("total_pages", "document_title", "doc_type"):
            if key in doc.metadata:
                meta[key] = doc.metadata[key]
        return meta

    def split_document(self, doc: Document) -> List[Chunk]:
        cleaned_text = TextCleaner.clean(doc.content)
        if not cleaned_text:
            return []

        blocks = self._split_blocks(cleaned_text)
        prefix = self._make_file_prefix(doc.metadata.get("file_name", "doc"))

        chunks: List[Chunk] = []
        current_blocks: List[str] = []
        current_tokens = 0
        chunk_idx = 1
        active_section = doc.metadata.get("section_title", "General Regulations")

        for blk in blocks:
            blk = blk.strip()
            if not blk:
                continue
            blk_tokens = self._approx_token_count(blk)

            if current_tokens + blk_tokens > self.target_tokens and current_blocks:
                chunk_text = "\n\n".join(current_blocks)
                detected_section = TextCleaner.extract_section_title(chunk_text)
                if detected_section != "General Regulations":
                    active_section = detected_section
                chunk_id = f"{prefix}_p{doc.page_number}_c{chunk_idx}"
                chunks.append(
                    Chunk(
                        chunk_id=chunk_id,
                        text=chunk_text,
                        token_count=current_tokens,
                        metadata=self._build_metadata(doc, active_section, chunk_idx),
                    )
                )
                chunk_idx += 1

                if self.overlap > 0 and len(current_blocks) > 1:
                    last_blk = current_blocks[-1]
                    has_table = any(TableParser.is_table_row(ln) for ln in last_blk.splitlines())
                    if not has_table and self._approx_token_count(last_blk) <= max(self.overlap * 2, 100):
                        current_blocks = [last_blk, blk]
                        current_tokens = self._approx_token_count(last_blk) + blk_tokens
                        continue

                current_blocks = [blk]
                current_tokens = blk_tokens
            else:
                current_blocks.append(blk)
                current_tokens += blk_tokens

        if current_blocks:
            chunk_text = "\n\n".join(current_blocks)
            detected_section = TextCleaner.extract_section_title(chunk_text)
            if detected_section != "General Regulations":
                active_section = detected_section
            chunk_id = f"{prefix}_p{doc.page_number}_c{chunk_idx}"
            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    text=chunk_text,
                    token_count=current_tokens,
                    metadata=self._build_metadata(doc, active_section, chunk_idx),
                )
            )

        return chunks

