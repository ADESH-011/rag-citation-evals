"""Tests for LayoutHintExtractor."""
import unittest
from rag_evals.ingest.pdf_layout_hints import LayoutHintExtractor

class TestLayoutHints(unittest.TestCase):
    def test_headings_and_bullets(self):
        self.assertTrue(LayoutHintExtractor.is_heading("Section 4.1 Attendance"))
        self.assertTrue(LayoutHintExtractor.is_heading("EXAMINATION RULES"))
        self.assertTrue(LayoutHintExtractor.is_bullet("- Minimum 75% attendance"))
        self.assertFalse(LayoutHintExtractor.is_heading("course at most once per semester."))

    def test_strip_headers_footers(self):
        pages = [
            ["University Policy Header", "Body content page one.", "Footer Banner   Page 1"],
            ["University Policy Header", "Body content page two.", "Footer Banner   Page 2"],
            ["University Policy Header", "Body content page three.", "Footer Banner   Page 3"],
        ]
        stripped = LayoutHintExtractor.strip_headers_footers(pages)
        for idx, lines in enumerate(stripped, start=1):
            joined = "\n".join(lines)
            self.assertNotIn("University Policy Header", joined)
            self.assertNotIn("Footer Banner", joined)
            self.assertIn("Body content", joined)
