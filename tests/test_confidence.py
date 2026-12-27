"""Unit tests for confidence scorer."""

import unittest
from rag_evals.generation.confidence import ConfidenceScorer
from rag_evals.generation.verifier import VerificationResult
from rag_evals.retrieval.hybrid import RetrievedChunk


class TestConfidence(unittest.TestCase):
    def test_confidence_valid(self):
        chunks = [RetrievedChunk("c1", "text", 0.9, 1)]
        v_res = VerificationResult(is_valid=True, cited_ids=["c1"], valid_ids=["c1"], invalid_ids=[])
        score = ConfidenceScorer.calculate(chunks, v_res, is_refusal=False)
        self.assertGreaterEqual(score, 0.7)

    def test_confidence_normalizes_raw_bm25_scores(self):
        chunks = [RetrievedChunk("c1", "text", 12.0, 1)]
        v_res = VerificationResult(is_valid=True, cited_ids=["c1"], valid_ids=["c1"], invalid_ids=[])
        score = ConfidenceScorer.calculate(chunks, v_res, is_refusal=False)
        self.assertLess(score, 1.0)
        self.assertGreater(score, 0.6)
        weak_bm25 = [RetrievedChunk("c1", "text", 0.2, 1)]
        weak_score = ConfidenceScorer.calculate(weak_bm25, v_res, is_refusal=False)
        self.assertGreater(score, weak_score)


if __name__ == "__main__":
    unittest.main()
