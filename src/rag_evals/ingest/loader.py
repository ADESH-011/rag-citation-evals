"""Load documents from raw files with metadata preservation."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Dict, Any

from rag_evals.ingest.pdf_layout_hints import LayoutHintExtractor
from rag_evals.ingest.table_parser import TableParser

@dataclass
class Document:
    doc_id: str
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def file_name(self) -> str:
        return self.metadata.get("file_name", "")

    @property
    def page_number(self) -> int:
        return self.metadata.get("page_number", 1)

class DocumentLoader:
    """Loads plain text, markdown, or PDF documents into structured Document objects."""

    @staticmethod
    def load_file(file_path: Path) -> List[Document]:
        file_path = Path(file_path)
        if not file_path.is_file():
            raise FileNotFoundError(f"File not found: {file_path}")

        suffix = file_path.suffix.lower()
        if suffix in (".txt", ".md"):
            return DocumentLoader._load_text(file_path)
        elif suffix == ".pdf":
            return DocumentLoader._load_pdf(file_path)
        else:
            raise ValueError(f"Unsupported file format: {suffix}")

    @staticmethod
    def _load_text(file_path: Path) -> List[Document]:
        text = file_path.read_text(encoding="utf-8")
        # Approximate 500-word pages for text files
        paragraphs = text.split("\n\n")
        pages = []
        current_page_text = []
        current_word_count = 0
        page_num = 1

        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            words = len(para.split())
            if current_word_count + words > 450 and current_page_text:
                pages.append(Document(
                    doc_id=f"{file_path.stem}_p{page_num}",
                    content="\n\n".join(current_page_text),
                    metadata={
                        "file_name": file_path.name,
                        "file_path": str(file_path),
                        "page_number": page_num
                    }
                ))
                page_num += 1
                current_page_text = [para]
                current_word_count = words
            else:
                current_page_text.append(para)
                current_word_count += words

        if current_page_text:
            pages.append(Document(
                doc_id=f"{file_path.stem}_p{page_num}",
                content="\n\n".join(current_page_text),
                metadata={
                    "file_name": file_path.name,
                    "file_path": str(file_path),
                    "page_number": page_num
                }
            ))
        return pages

    @staticmethod
    def _extract_pdf_page_lines(page: Any) -> List[str]:
        try:
            raw = page.extract_text(extraction_mode="layout") or ""
        except TypeError:
            raw = page.extract_text() or ""
        return raw.replace("\r\n", "\n").replace("\r", "\n").splitlines()

    @staticmethod
    def _normalize_pdf_lines(lines: List[str]) -> str:
        raw_text = "\n".join(lines)
        with_tables = TableParser.normalize_pdf_tables(raw_text)
        normalized: List[str] = []
        blank_streak = 0
        for ln in with_tables.splitlines():
            stripped = ln.strip()
            if not stripped:
                blank_streak += 1
                if blank_streak <= 1:
                    normalized.append("")
                continue
            blank_streak = 0
            if TableParser.is_table_row(stripped):
                normalized.append(stripped)
            else:
                normalized.append(stripped)
        return "\n".join(normalized).strip()

    @staticmethod
    def _load_pdf(file_path: Path) -> List[Document]:
        try:
            from pypdf import PdfReader
            reader = PdfReader(str(file_path))
            pages_lines = [DocumentLoader._extract_pdf_page_lines(page) for page in reader.pages]
            stripped_pages = LayoutHintExtractor.strip_headers_footers(pages_lines)
            total_pages = len(reader.pages)
            doc_title = file_path.stem.replace("_", " ").title()

            docs = []
            last_section = "General Regulations"
            from rag_evals.ingest.cleaner import TextCleaner
            for i, page_lines in enumerate(stripped_pages):
                text = DocumentLoader._normalize_pdf_lines(page_lines)
                detected = TextCleaner.extract_section_title(text)
                if detected != "General Regulations":
                    last_section = detected
                docs.append(Document(
                    doc_id=f"{file_path.stem}_p{i+1}",
                    content=text,
                    metadata={
                        "file_name": file_path.name,
                        "file_path": str(file_path),
                        "page_number": i + 1,
                        "total_pages": total_pages,
                        "document_title": doc_title,
                        "doc_type": "pdf",
                        "section_title": last_section,
                    }
                ))
            return docs
        except ImportError:
            # Fallback if pypdf is not installed
            return DocumentLoader._load_text(file_path)
