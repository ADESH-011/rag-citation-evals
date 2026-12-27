"""Tests for HealthChecker."""
import unittest, tempfile
from pathlib import Path
from rag_evals.api.health import HealthChecker

class TestHealthChecker(unittest.TestCase):
    def test_missing_data(self):
        hc = HealthChecker(data_dir="/tmp/nonexistent_test_dir")
        self.assertEqual(hc.check_corpus()["status"], "missing")
        self.assertEqual(hc.check_all()["overall"], "degraded")

    def test_valid_data(self):
        with tempfile.TemporaryDirectory() as td:
            corpus = Path(td) / "corpus"
            corpus.mkdir()
            (corpus / "sample.txt").write_text("sample")
            hc = HealthChecker(data_dir=td)
            self.assertEqual(hc.check_corpus()["status"], "ok")

    def test_raw_dir_and_overall_healthy(self):
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td) / "raw"
            idx = Path(td) / "index"
            raw.mkdir()
            idx.mkdir()
            (raw / "doc.pdf").write_text("pdf")
            (idx / "bm25.json").write_text("{}")
            (idx / "vector_store.json").write_text("{}")
            hc = HealthChecker(data_dir=td)
            self.assertEqual(hc.check_all()["overall"], "healthy")
