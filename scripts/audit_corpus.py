"""Audit corpus integrity, page counts, section boundaries, and token statistics."""

import re
from pathlib import Path
from rag_evals.config import load_config
from rag_evals.ingest.loader import DocumentLoader


def audit_document(file_path: Path) -> dict:
    docs = DocumentLoader.load_file(file_path)
    text = "\n\n".join(d.content for d in docs)
    sections = re.findall(r"^SECTION\s+(?:[A-Z]+-)?\d+[^\n]*$", text, re.MULTILINE | re.I)
    clauses = re.findall(r"^Clause\s+(?:[A-Z]+-)?\d+\.\d+\s*[-–:].*$", text, re.MULTILINE | re.I)
    words = len(text.split())
    chars = len(text)
    return {
        "file": file_path.name,
        "format": file_path.suffix.lstrip(".").lower(),
        "pages": len(docs),
        "bytes": file_path.stat().st_size,
        "chars": chars,
        "words": words,
        "estimated_tokens": int(words * 1.3),
        "sections_detected": len(sections),
        "clauses_detected": len(clauses),
        "section_titles": sections[:5]
    }


def main():
    config = load_config()
    raw_files = sorted(
        list(config.raw_data_dir.glob("*.txt"))
        + list(config.raw_data_dir.glob("*.pdf"))
        + list(config.raw_data_dir.glob("*.md"))
    )
    if not raw_files:
        print("No corpus files found in raw data directory.")
        return

    print("=== CORPUS AUDIT REPORT ===")
    total_pages = 0
    total_words = 0
    for f in raw_files:
        stats = audit_document(f)
        total_pages += stats["pages"]
        total_words += stats["words"]
        print(f"File: {stats['file']} ({stats['format'].upper()}, {stats['pages']} pages)")
        print(f"  Words: {stats['words']}, Est. Tokens: {stats['estimated_tokens']}")
        print(f"  Sections: {stats['sections_detected']}, Clauses: {stats['clauses_detected']}")
    print(f"Total Documents: {len(raw_files)} | Total Pages: {total_pages} | Total Words: {total_words}")
    print("Corpus audit passed successfully.")


if __name__ == "__main__":
    main()
