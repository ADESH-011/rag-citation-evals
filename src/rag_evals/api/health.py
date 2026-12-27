"""System health check for RAG pipeline components."""

import time
from pathlib import Path
from typing import Dict, Any


class HealthChecker:
    """Verifies operational readiness of corpus, processed chunks, and indices."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)

    def check_corpus(self) -> Dict[str, Any]:
        raw_dir = self.data_dir / "raw"
        legacy_dir = self.data_dir / "corpus"
        raw_count = len([p for p in raw_dir.glob("*") if p.is_file()]) if raw_dir.exists() else 0
        legacy_count = len([p for p in legacy_dir.glob("*") if p.is_file()]) if legacy_dir.exists() else 0
        count = raw_count + legacy_count
        return {"status": "ok" if count > 0 else "missing", "file_count": count}

    def check_index(self) -> Dict[str, Any]:
        idx_dir = self.data_dir / "index"
        bm25 = (idx_dir / "bm25.json").exists()
        vector = (idx_dir / "vector_store.json").exists()
        faiss_idx = (idx_dir / "vector_store.faiss").exists()
        return {
            "status": "ok" if bm25 and vector else "degraded",
            "bm25": bm25,
            "vector_store": vector,
            "faiss": faiss_idx,
        }

    def check_all(self) -> Dict[str, Any]:
        corpus = self.check_corpus()
        index = self.check_index()
        overall = "healthy" if (corpus["status"] == "ok" and index["status"] == "ok") else "degraded"
        return {
            "timestamp": time.time(),
            "corpus": corpus,
            "index": index,
            "overall": overall,
        }

