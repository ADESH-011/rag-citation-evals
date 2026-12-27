"""Dense vector store backed by FAISS IndexFlatIP with vectorized NumPy cosine fallback."""

import json
from pathlib import Path
from typing import List, Dict, Any, Tuple, Optional

import numpy as np

try:
    import faiss  # type: ignore

    _HAS_FAISS = True
except ImportError:
    faiss = None  # type: ignore
    _HAS_FAISS = False


class VectorStore:
    """Cosine-similarity vector store using L2-normalized FAISS inner-product search."""

    def __init__(self, use_faiss: bool = True):
        self.chunk_ids: List[str] = []
        self.vectors: List[List[float]] = []
        self.metadata_store: Dict[str, Dict[str, Any]] = {}
        self.dimension: Optional[int] = None
        self.backend: str = "faiss" if (use_faiss and _HAS_FAISS) else "numpy"
        self._index: Optional[Any] = None
        self._matrix: Optional[np.ndarray] = None

    @staticmethod
    def _to_normalized_float32(vectors: List[List[float]]) -> np.ndarray:
        arr = np.asarray(vectors, dtype=np.float32)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        norms = np.linalg.norm(arr, axis=1, keepdims=True)
        norms = np.where(norms == 0.0, 1.0, norms)
        return arr / norms

    def _init_backend(self, dim: int):
        self.dimension = dim
        if self.backend == "faiss" and self._index is None:
            self._index = faiss.IndexFlatIP(dim)

    def add(self, chunk_id: str, vector: List[float], metadata: Dict[str, Any]):
        self.add_batch([chunk_id], [vector], [metadata])

    def add_batch(
        self,
        chunk_ids: List[str],
        vectors: List[List[float]],
        metadatas: List[Dict[str, Any]],
    ):
        if not chunk_ids:
            return
        if not (len(chunk_ids) == len(vectors) == len(metadatas)):
            raise ValueError("chunk_ids, vectors, and metadatas must have equal length.")

        dim = len(vectors[0])
        if dim == 0:
            raise ValueError("Vectors must be non-empty.")
        if self.dimension is not None and any(len(v) != self.dimension for v in vectors):
            raise ValueError(f"Vector dimension mismatch: expected {self.dimension}.")
        if any(len(v) != dim for v in vectors):
            raise ValueError("All vectors in a batch must share the same dimension.")

        if self.dimension is None:
            self._init_backend(dim)

        normed = self._to_normalized_float32(vectors)
        self.chunk_ids.extend(chunk_ids)
        self.vectors.extend(vectors)
        for cid, meta in zip(chunk_ids, metadatas):
            self.metadata_store[cid] = meta

        if self.backend == "faiss" and self._index is not None:
            self._index.add(np.ascontiguousarray(normed, dtype=np.float32))
        else:
            self._matrix = normed if self._matrix is None else np.vstack([self._matrix, normed])

    @staticmethod
    def _cosine_similarity(a: List[float], b: List[float]) -> float:
        va = np.asarray(a, dtype=np.float32)
        vb = np.asarray(b, dtype=np.float32)
        denom = float(np.linalg.norm(va) * np.linalg.norm(vb))
        return 0.0 if denom == 0.0 else float(np.dot(va, vb) / denom)

    def search(self, query_vector: List[float], top_k: int = 10) -> List[Tuple[str, float, Dict[str, Any]]]:
        if not self.chunk_ids or top_k <= 0:
            return []
        if self.dimension is not None and len(query_vector) != self.dimension:
            raise ValueError(
                f"Query vector dimension {len(query_vector)} does not match index dimension {self.dimension}."
            )

        q_arr = np.ascontiguousarray(self._to_normalized_float32([query_vector]), dtype=np.float32)
        k = min(top_k, len(self.chunk_ids))
        results: List[Tuple[str, float, Dict[str, Any]]] = []

        if self.backend == "faiss" and self._index is not None:
            scores, indices = self._index.search(q_arr, k)
            for idx, score in zip(indices[0], scores[0]):
                if idx < 0 or idx >= len(self.chunk_ids):
                    continue
                cid = self.chunk_ids[idx]
                results.append((cid, float(score), self.metadata_store.get(cid, {})))
            return results

        if self._matrix is None:
            self._matrix = self._to_normalized_float32(self.vectors)
        scores = self._matrix @ q_arr[0]
        top_indices = np.argsort(-scores)[:k]
        for idx in top_indices:
            cid = self.chunk_ids[int(idx)]
            results.append((cid, float(scores[int(idx)]), self.metadata_store.get(cid, {})))
        return results

    def _rebuild_index_from_vectors(self):
        self._index = None
        self._matrix = None
        if not self.vectors:
            self.dimension = None
            return
        self._init_backend(len(self.vectors[0]))
        normed = self._to_normalized_float32(self.vectors)
        if self.backend == "faiss" and self._index is not None:
            self._index.add(np.ascontiguousarray(normed, dtype=np.float32))
        else:
            self._matrix = normed

    def save(self, path: Path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        meta_path = path.with_suffix(".json") if path.suffix == ".faiss" else path
        faiss_path = path.with_suffix(".faiss")

        if self.backend == "faiss" and self._index is not None:
            faiss.write_index(self._index, str(faiss_path))

        data = {
            "backend": self.backend,
            "dimension": self.dimension,
            "faiss_index_file": faiss_path.name if self.backend == "faiss" and self._index is not None else None,
            "chunk_ids": self.chunk_ids,
            "vectors": self.vectors,
            "metadata_store": self.metadata_store,
        }
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def load(self, path: Path):
        path = Path(path)
        meta_path = path.with_suffix(".json") if path.suffix == ".faiss" else path
        with open(meta_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.chunk_ids = data["chunk_ids"]
        self.vectors = data.get("vectors", [])
        self.metadata_store = data["metadata_store"]
        self.dimension = data.get("dimension") or (len(self.vectors[0]) if self.vectors else None)
        self._index = None
        self._matrix = None

        faiss_rel = data.get("faiss_index_file")
        faiss_path = (meta_path.parent / faiss_rel) if faiss_rel else meta_path.with_suffix(".faiss")

        if _HAS_FAISS and faiss_path.is_file():
            self.backend = "faiss"
            self._index = faiss.read_index(str(faiss_path))
            if self.dimension is None:
                self.dimension = self._index.d
        elif self.vectors:
            self.backend = "faiss" if _HAS_FAISS else "numpy"
            self._rebuild_index_from_vectors()

