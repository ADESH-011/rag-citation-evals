"""Unit tests for multi-query expansion."""

import unittest
from rag_evals.retrieval.multi_query import MultiQueryGenerator


class TestRetrievalAdvanced(unittest.TestCase):
    def test_multi_query(self):
        exp = MultiQueryGenerator.expand("What is the penalty for plagiarism?")
        self.assertGreaterEqual(len(exp), 2)
        self.assertIn("penalty", exp[0].lower())


if __name__ == "__main__":
    unittest.main()
