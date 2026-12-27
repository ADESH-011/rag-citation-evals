"""Unit tests for multi-PDF corpus acquisition and audit tools."""

import unittest
import json
from rag_evals.config import load_config
from scripts.audit_corpus import audit_document


class TestCorpus(unittest.TestCase):
    def test_corpus_exists_and_valid(self):
        config = load_config()
        corpus_path = config.raw_data_dir / "university_regulations_handbook.txt"
        self.assertTrue(corpus_path.exists(), "Baseline handbook file must exist in data/raw")
        stats = audit_document(corpus_path)
        self.assertGreater(stats["words"], 500)
        self.assertGreaterEqual(stats["sections_detected"], 6)
        self.assertGreaterEqual(stats["clauses_detected"], 15)

        pdf_files = sorted(config.raw_data_dir.glob("*.pdf"))
        self.assertGreaterEqual(len(pdf_files), 4, "Corpus must include multiple real PDFs")
        pdf_pages = sum(audit_document(pdf)["pages"] for pdf in pdf_files)
        self.assertGreaterEqual(pdf_pages, 50, "Multi-PDF corpus must be at least 50 pages")
        self.assertLessEqual(pdf_pages, 200, "Multi-PDF corpus must stay within 50-200 pages")

    def test_manifest_integrity(self):
        config = load_config()
        manifest_path = config.raw_data_dir.parent / "corpus_manifest.json"
        self.assertTrue(manifest_path.exists())
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(data["total_documents"], 5)
        self.assertGreaterEqual(data.get("total_pages", 0), 50)
        filenames = {doc["filename"] for doc in data["documents"]}
        self.assertIn("university_regulations_handbook.txt", filenames)
        self.assertTrue(any(name.endswith(".pdf") for name in filenames))


if __name__ == "__main__":
    unittest.main()
