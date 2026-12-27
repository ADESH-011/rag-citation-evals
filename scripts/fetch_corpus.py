"""Prepare the synthetic benchmark document corpus and write its manifest."""

import argparse
import hashlib
import json
from pathlib import Path
from rag_evals.config import load_config

def compute_sha256(filepath: Path) -> str:
    hasher = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def _count_pages(filepath: Path) -> int:
    if filepath.suffix.lower() == ".pdf":
        try:
            from pypdf import PdfReader
            return len(PdfReader(str(filepath)).pages)
        except Exception:
            return 1
    words = len(filepath.read_text(encoding="utf-8").split())
    return max(1, (words + 449) // 450)


def generate_manifest(raw_dir: Path, output_file: Path) -> dict:
    files = sorted(list(raw_dir.glob("*.txt")) + list(raw_dir.glob("*.pdf")) + list(raw_dir.glob("*.md")))
    manifest = {
        "corpus_name": "Northbridge University Academic Regulations, Syllabi & Policy Corpus (AY 2026-2027)",
        "total_documents": len(files),
        "total_pages": 0,
        "documents": []
    }
    for file in files:
        pages = _count_pages(file)
        manifest["total_pages"] += pages
        manifest["documents"].append({
            "filename": file.name,
            "bytes": file.stat().st_size,
            "pages": pages,
            "sha256": compute_sha256(file),
            "format": file.suffix.lstrip(".")
        })
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    return manifest

def main():
    parser = argparse.ArgumentParser(description="Acquire corpus documents and write manifest.")
    parser.add_argument("--output-dir", default=None, help="Directory to store raw corpus")
    parser.add_argument("--build-pdfs", action="store_true", help="Regenerate multi-page university PDF corpus")
    args = parser.parse_args()

    config = load_config()
    raw_dir = Path(args.output_dir) if args.output_dir else config.raw_data_dir
    raw_dir.mkdir(parents=True, exist_ok=True)

    if args.build_pdfs:
        from scripts.generate_corpus_pdfs import build_all_corpus_pdfs
        build_all_corpus_pdfs(raw_dir)

    manifest_path = config.raw_data_dir.parent / "corpus_manifest.json"
    manifest = generate_manifest(raw_dir, manifest_path)
    print(f"Corpus manifest written: {manifest['total_documents']} documents, {manifest['total_pages']} total pages.")

if __name__ == "__main__":
    main()
