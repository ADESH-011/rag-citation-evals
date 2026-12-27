"""UI and citation formatter smoke tests."""

import tempfile
import unittest
from pathlib import Path
from rag_evals.api.schemas import QueryRequest
from rag_evals.api.server import RAGApiServer
from rag_evals.generation.verifier import CitationVerifier
from rag_evals.ui.live_indexer import ingest_uploaded_files, sanitize_filename

class TestUI(unittest.TestCase):
    def test_app_script_exists(self):
        app_path = Path("app.py")
        self.assertTrue(app_path.is_file())
        source = app_path.read_text(encoding="utf-8")
        compile(source, "app.py", "exec")
        self.assertNotIn("98.4%", source)
        self.assertIn("RAGApiServer", source)
        self.assertIn("invalid_citations", source)
        self.assertIn("uncited_claims", source)
        self.assertIn("ingest_uploaded_files", source)
        self.assertIn("compare_retrievers", source)
        self.assertIn("highlight_html", source)
        self.assertIn("selected_citation", source)

    def test_live_upload_isolated_workspace(self):
        self.assertEqual(sanitize_filename("../../evil file$.pdf"), "evil_file_.pdf")
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "ws"
            sample_txt = b"SECTION 99: ROBOTICS LAB\n\nClause 99.1 - Battery Safety:\nLithium-polymer batteries must be charged inside fireproof steel cabinets."
            pdf_bytes = Path("data/raw/grad_studies_and_fellowships_2026.pdf").read_bytes()
            info = ingest_uploaded_files(
                [("robotics_policy.txt", sample_txt), ("../grad_copy.pdf", pdf_bytes)],
                workspace_dir=ws,
                include_existing=False,
            )
            self.assertEqual(info["total_documents"], 2)
            self.assertGreaterEqual(info["total_pages"], 8)
            self.assertTrue((ws / "index" / "vector_store.faiss").exists())

            srv = RAGApiServer(info["config"])
            res = srv.handle_query(QueryRequest(query="Where must lithium-polymer batteries be charged?", top_k=3))
            self.assertFalse(res.is_refusal)
            self.assertTrue(res.citation_valid)
            self.assertIn("fireproof", res.citations[0].supporting_sentence.lower())

    def test_citation_badge_extraction(self):
        text = "Under Clause 1.2 [univ_reg_p1_c1], penalties are strictly enforced."
        cids = CitationVerifier.extract_citations(text)
        self.assertEqual(cids, ["univ_reg_p1_c1"])

if __name__ == "__main__":
    unittest.main()
