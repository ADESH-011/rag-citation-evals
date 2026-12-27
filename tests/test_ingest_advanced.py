"""Unit tests for PDF table parser, layout extraction, and unique chunk IDs."""

import unittest
from pathlib import Path
from rag_evals.ingest.table_parser import TableParser
from rag_evals.ingest.loader import DocumentLoader
from rag_evals.ingest.chunker import Chunker


class TestIngestAdvanced(unittest.TestCase):
    def test_table_parser(self):
        sample = "| Grade | Points |\n|---|---|\n| A | 4.0 |"
        tables = TableParser.extract_tables(sample)
        self.assertEqual(len(tables), 1)

    def test_normalize_pdf_table_with_wrapped_cells(self):
        raw = (
            " Standing Tier        Max Credits        Target\n\n"
            " Academic Warning     16 credits         Term GPA\n"
            "                                         >= 2.00\n\n"
            " Probation            14 credits         Term GPA >= 2.10\n"
        )
        md = TableParser.normalize_pdf_tables(raw)
        tables = TableParser.extract_tables(md)
        self.assertEqual(len(tables), 1)
        self.assertIn("| Academic Warning | 16 credits | Term GPA >= 2.00 |", tables[0])

    def test_real_pdf_load_and_unique_chunk_ids(self):
        pdf_path = Path("data/raw/reg_academic_code_2026.pdf")
        docs = DocumentLoader.load_file(pdf_path)
        self.assertGreaterEqual(len(docs), 10)
        self.assertEqual(docs[0].page_number, 1)
        chunker = Chunker(target_chunk_tokens=450, overlap_tokens=50)
        c1 = chunker.split_document(docs[1])
        docs2 = DocumentLoader.load_file(Path("data/raw/res_it_research_policy_2026.pdf"))
        c2 = chunker.split_document(docs2[0])
        self.assertNotEqual(c1[0].chunk_id.split("_p")[0], c2[0].chunk_id.split("_p")[0])


if __name__ == "__main__":
    unittest.main()
