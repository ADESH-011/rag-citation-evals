"""End-to-end smoke test verifying clean imports across core modules."""
import unittest

class TestE2ESmoke(unittest.TestCase):
    def test_core_imports(self):
        modules = [
            "rag_evals.config",
            "rag_evals.ingest.loader",
            "rag_evals.ingest.cleaner",
            "rag_evals.ingest.chunker",
            "rag_evals.ingest.table_parser",
            "rag_evals.ingest.pdf_layout_hints",
            "rag_evals.index.bm25",
            "rag_evals.index.vector_store",
            "rag_evals.index.embedder",
            "rag_evals.retrieval.hybrid",
            "rag_evals.retrieval.reranker",
            "rag_evals.retrieval.query_router",
            "rag_evals.generation.generator",
            "rag_evals.generation.verifier",
            "rag_evals.generation.confidence",
            "rag_evals.eval.retrieval_metrics",
            "rag_evals.eval.faithfulness",
            "rag_evals.eval.citation_metrics",
            "rag_evals.security.guardrails",
            "rag_evals.security.pii_scrubber",
            "rag_evals.observability.metrics_aggregator",
            "rag_evals.observability.alert_rules",
            "rag_evals.api.server",
            "rag_evals.api.http_app",
            "rag_evals.ui.highlighter",
            "rag_evals.ui.live_indexer",
        ]
        for m in modules:
            with self.subTest(module=m):
                __import__(m)
