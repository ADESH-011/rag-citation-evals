"""Unit tests for keyword highlighter."""

import unittest
from rag_evals.ui.highlighter import TextHighlighter

class TestHighlighter(unittest.TestCase):
    def test_highlight_markdown(self):
        text = "Penalties for plagiarism are strictly enforced."
        res = TextHighlighter.highlight_markdown(text, ["plagiarism"])
        self.assertIn("**plagiarism**", res)

    def test_highlight_ansi(self):
        text = "Attendance is compulsory."
        res = TextHighlighter.highlight_ansi(text, ["attendance"])
        self.assertIn("\033[1;33mAttendance\033[0m", res)

    def test_find_supporting_sentence_and_xss_safe_html(self):
        chunk = (
            "General campus office rules apply year round. "
            "First-time plagiarism incurs a failing grade (F) for the course. "
            "<script>alert(1)</script>"
        )
        sup = TextHighlighter.find_supporting_sentence(chunk, "penalty for plagiarism")
        self.assertIn("plagiarism", sup)
        rendered = TextHighlighter.highlight_html(chunk, ["plagiarism"], supporting_sentence=sup)
        self.assertIn("<mark ", rendered)
        self.assertIn("<strong ", rendered)
        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)

if __name__ == "__main__":
    unittest.main()
