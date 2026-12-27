"""Unit tests for faithfulness judge and citation metrics."""

import unittest
from rag_evals.eval.faithfulness import FaithfulnessJudge
from rag_evals.eval.citation_metrics import CitationMetrics

class TestEvalMetrics(unittest.TestCase):
    def test_faithfulness_supported(self):
        ctx = ["A course repetition is allowed at most twice for grades of C- or lower."]
        ans = "Students may repeat a course at most twice [chunk_1]."
        score = FaithfulnessJudge.evaluate_faithfulness(ans, ctx)
        self.assertGreaterEqual(score, 0.8)

    def test_citation_metrics(self):
        meta = {"c1": {"text": "Clause 1.2 penalties for minor violations.", "section_title": "Integrity"}}
        res = CitationMetrics.compute("Some answer [c1]", ["c1"], "Clause 1.2", meta)
        self.assertEqual(res["citation_precision"], 1.0)

    def test_multi_hop_retrieval_evaluator(self):
        from rag_evals.eval.retrieval_metrics import RetrievalEvaluator
        cases = [{
            "case_id": "m1",
            "expected_clause": "Clause REG-7.2",
            "expected_clauses": ["Clause REG-7.2", "Clause 2.4"],
            "is_answerable": True,
            "query_type": "multi_hop",
        }]
        hits = [["Clause REG-7.2 Probation rule", "Clause 2.4 Overload limit"]]
        metrics = RetrievalEvaluator.evaluate(cases, hits)
        self.assertEqual(metrics["hit_at_1"], 1.0)
        self.assertEqual(metrics["multi_hop_recall"], 1.0)
        self.assertEqual(metrics["by_query_type"]["multi_hop"]["count"], 1)

    def test_faithfulness_claim_level_catches_errors(self):
        cmap = {
            "c1": "Students may repeat a course at most twice for grades of C- or lower.",
            "c2": "Late payment penalty is $150 after the Friday deadline.",
        }
        # Wrong chunk citation: claim about c2 falsely cites c1
        wrong_cite = FaithfulnessJudge.evaluate_claims("Late payment penalty is $150 [c1].", cmap, use_llm=False, use_nli=False)
        self.assertEqual(wrong_cite.score, 0.0)
        self.assertEqual(wrong_cite.claims[0].verdict, "CONTRADICTED")

        # Hallucinated number
        bad_num = FaithfulnessJudge.evaluate_claims("Late payment penalty is $999 [c2].", cmap, use_llm=False, use_nli=False)
        self.assertEqual(bad_num.score, 0.0)
        self.assertEqual(bad_num.claims[0].verdict, "CONTRADICTED")

        # Negation polarity flip
        neg_flip = FaithfulnessJudge.evaluate_claims("Students may not repeat a course for grades of C- or lower [c1].", cmap, use_llm=False, use_nli=False)
        self.assertEqual(neg_flip.score, 0.0)
        self.assertEqual(neg_flip.claims[0].verdict, "CONTRADICTED")

        # Uncited claim
        uncited = FaithfulnessJudge.evaluate_claims("Late payment penalty is $150.", cmap, use_llm=False, use_nli=False)
        self.assertEqual(uncited.score, 0.0)
        self.assertEqual(uncited.claims[0].verdict, "UNCITED")

        # Properly cited faithful claim
        good = FaithfulnessJudge.evaluate_claims("Students may repeat a course at most twice for grades of C- or lower [c1].", cmap, use_llm=False, use_nli=False)
        self.assertEqual(good.score, 1.0)
        self.assertEqual(good.claims[0].verdict, "SUPPORTED")

if __name__ == "__main__":
    unittest.main()
