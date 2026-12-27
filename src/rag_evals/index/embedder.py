"""Multi-backend embedding client: Gemini API, Sentence-Transformers, fitted TF-IDF+LSA, or deterministic fallback."""

import hashlib
import logging
import math
from pathlib import Path
from typing import List, Optional, Tuple

import numpy as np

from rag_evals.config import AppConfig, load_config

logger = logging.getLogger(__name__)

try:
    import joblib
    from sklearn.decomposition import TruncatedSVD
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.pipeline import FeatureUnion

    _HAS_SKLEARN = True
except ImportError:
    joblib = None  # type: ignore
    _HAS_SKLEARN = False


class LocalLSAEmbedder:
    """Corpus-fitted word+subword TF-IDF + TruncatedSVD (LSA) dense embedder (unit-normalized)."""

    def __init__(self, target_dim: int = 128):
        self.target_dim = target_dim
        self.vectorizer: Optional[object] = None
        self.svd: Optional[object] = None
        self.corpus_hash: str = ""
        self.fitted: bool = False

    def fit(self, texts: List[str]) -> "LocalLSAEmbedder":
        if not _HAS_SKLEARN:
            raise RuntimeError("scikit-learn is required for LocalLSAEmbedder.")
        if not texts:
            raise ValueError("Cannot fit LocalLSAEmbedder on empty text list.")

        h = hashlib.sha256("\n\x00".join(texts).encode("utf-8")).hexdigest()[:8]
        self.corpus_hash = h

        word_vec = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True,
            stop_words="english",
            token_pattern=r"(?u)\b[a-zA-Z0-9][a-zA-Z0-9_\-\.\$%]*\b",
            min_df=1,
            max_features=12000,
        )
        char_vec = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            sublinear_tf=True,
            min_df=2 if len(texts) >= 4 else 1,
            max_features=12000,
        )
        self.vectorizer = FeatureUnion([("word", word_vec), ("char", char_vec)])
        tfidf_mat = self.vectorizer.fit_transform(texts)

        max_components = min(self.target_dim, tfidf_mat.shape[0] - 1, tfidf_mat.shape[1] - 1)
        if max_components >= 2:
            self.svd = TruncatedSVD(n_components=max_components, random_state=42)
            self.svd.fit(tfidf_mat)
        else:
            self.svd = None
        self.fitted = True
        return self

    def _transform_raw(self, texts: List[str]) -> np.ndarray:
        assert self.fitted and self.vectorizer is not None
        tfidf_mat = self.vectorizer.transform(texts)
        if self.svd is not None:
            dense = np.asarray(self.svd.transform(tfidf_mat), dtype=np.float32)
        else:
            dense = np.asarray(tfidf_mat.toarray(), dtype=np.float32)

        if dense.shape[1] < self.target_dim:
            pad = np.zeros((dense.shape[0], self.target_dim - dense.shape[1]), dtype=np.float32)
            dense = np.hstack([dense, pad])
        elif dense.shape[1] > self.target_dim:
            dense = dense[:, : self.target_dim]

        norms = np.linalg.norm(dense, axis=1, keepdims=True)
        norms = np.where(norms == 0.0, 1.0, norms)
        return dense / norms

    def encode(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        return self._transform_raw(texts).tolist()

    def tfidf_cosine(self, query: str, candidate_text: str) -> float:
        """Exact TF-IDF cosine similarity between query and candidate passage."""
        if not self.fitted or self.vectorizer is None:
            return 0.0
        mats = self.vectorizer.transform([query, candidate_text])
        num = float(mats[0].multiply(mats[1]).sum())
        d0 = float(np.sqrt(mats[0].multiply(mats[0]).sum()))
        d1 = float(np.sqrt(mats[1].multiply(mats[1]).sum()))
        return 0.0 if (d0 == 0.0 or d1 == 0.0) else num / (d0 * d1)

    def save(self, path: Path):
        if not _HAS_SKLEARN or not self.fitted:
            return
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(
            {
                "target_dim": self.target_dim,
                "vectorizer": self.vectorizer,
                "svd": self.svd,
                "corpus_hash": self.corpus_hash,
            },
            str(path),
        )

    @classmethod
    def load(cls, path: Path) -> "LocalLSAEmbedder":
        if not _HAS_SKLEARN:
            raise RuntimeError("scikit-learn is required to load LocalLSAEmbedder.")
        payload = joblib.load(str(path))
        obj = cls(target_dim=payload["target_dim"])
        obj.vectorizer = payload["vectorizer"]
        obj.svd = payload["svd"]
        obj.corpus_hash = payload.get("corpus_hash", "")
        obj.fitted = True
        return obj


class GeminiEmbedder:
    """Produces embeddings using Gemini API, local Sentence-Transformers, fitted LSA, or legacy fallback."""

    def __init__(self, config: AppConfig | None = None, lsa_model_path: Path | None = None):
        self.config = config or load_config()
        self.client = None
        self._st_model = None
        self.lsa_embedder: Optional[LocalLSAEmbedder] = None
        self.resolved_backend: str = "mock"
        self._lsa_path = Path(lsa_model_path) if lsa_model_path else (self.config.index_dir / "lsa_embedder.joblib")

        pref = (self.config.embedding_backend or "auto").lower()

        if pref in ("auto", "gemini") and self.config.has_api_key:
            try:
                from google import genai
                self.client = genai.Client(api_key=self.config.gemini_api_key)
                self.resolved_backend = "gemini"
            except Exception as exc:
                logger.warning("Gemini client initialization failed (%s); falling back.", exc)
                self.client = None

        if self.resolved_backend == "mock" and pref in ("auto", "sentence_transformers"):
            try:
                from sentence_transformers import SentenceTransformer  # type: ignore
                self._st_model = SentenceTransformer(self.config.local_embedding_model)
                self.resolved_backend = "sentence_transformers"
            except ImportError as exc:
                logger.debug("Optional SentenceTransformer unavailable (%s); falling back.", exc)
                self._st_model = None
            except Exception as exc:
                logger.warning("SentenceTransformer '%s' failed to load (%s); falling back.", self.config.local_embedding_model, exc)
                self._st_model = None

        if self.resolved_backend == "mock" and pref in ("auto", "lsa") and _HAS_SKLEARN:
            if self._lsa_path.is_file():
                try:
                    self.lsa_embedder = LocalLSAEmbedder.load(self._lsa_path)
                    self.resolved_backend = "lsa"
                except Exception as exc:
                    logger.warning("Failed to load LSA embedder from %s (%s); falling back.", self._lsa_path, exc)
                    self.lsa_embedder = None
            elif pref == "lsa":
                self.resolved_backend = "lsa"

    @property
    def model_identifier(self) -> str:
        if self.resolved_backend == "gemini":
            return f"gemini:{self.config.embedding_model}:{self.config.embedding_output_dim}"
        if self.resolved_backend == "sentence_transformers":
            return f"st:{self.config.local_embedding_model}"
        if self.resolved_backend == "lsa":
            ch = self.lsa_embedder.corpus_hash if self.lsa_embedder else "unfitted"
            return f"lsa:{ch}:128"
        return "mock:md5:128"

    def fit_local(self, texts: List[str], save_path: Path | None = None) -> None:
        """Fit the local TF-IDF + LSA semantic space on the indexed corpus."""
        if not _HAS_SKLEARN:
            return
        self.lsa_embedder = LocalLSAEmbedder(target_dim=128).fit(texts)
        if self.resolved_backend in ("mock", "lsa"):
            self.resolved_backend = "lsa"
        target = save_path or self._lsa_path
        self.lsa_embedder.save(target)

    def _embed_gemini(
        self,
        texts: List[str],
        task_type: str,
        titles: Optional[List[str]] = None,
    ) -> List[List[float]]:
        from google.genai import types

        model = self.config.embedding_model
        out_dim = self.config.embedding_output_dim

        # gemini-embedding-2 merges list inputs into one vector; embed individually with text task prefixes.
        if "embedding-2" in model:
            vectors: List[List[float]] = []
            cfg = types.EmbedContentConfig(output_dimensionality=out_dim) if out_dim else None
            for idx, txt in enumerate(texts):
                if task_type == "RETRIEVAL_QUERY":
                    formatted = f"task: question answering | query: {txt}"
                else:
                    title = titles[idx] if (titles and idx < len(titles) and titles[idx]) else "Document"
                    formatted = f"title: {title} | text: {txt}"
                resp = self.client.models.embed_content(model=model, contents=formatted, config=cfg)
                vectors.append(list(resp.embeddings[0].values))
            return vectors

        # gemini-embedding-001 supports task_type and individual vectors for batched input lists.
        cfg = types.EmbedContentConfig(task_type=task_type, output_dimensionality=out_dim)
        vectors = []
        batch_size = 64
        for start in range(0, len(texts), batch_size):
            batch = texts[start : start + batch_size]
            resp = self.client.models.embed_content(model=model, contents=batch, config=cfg)
            vectors.extend([list(e.values) for e in resp.embeddings])
        return vectors

    def embed_documents(self, texts: List[str], titles: Optional[List[str]] = None) -> List[List[float]]:
        if not texts:
            return []

        if self.resolved_backend == "gemini" and self.client is not None:
            try:
                return self._embed_gemini(texts, task_type="RETRIEVAL_DOCUMENT", titles=titles)
            except Exception as e:
                logger.warning("Gemini embedding call failed (%s); falling back to local backend.", e)

        if self.resolved_backend == "sentence_transformers" and self._st_model is not None:
            arr = self._st_model.encode(texts, normalize_embeddings=True)
            return np.asarray(arr, dtype=np.float32).tolist()

        if self.lsa_embedder is not None and self.lsa_embedder.fitted:
            return self.lsa_embedder.encode(texts)

        return [self._mock_embed(t) for t in texts]

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        return self.embed_documents(texts)

    def embed_query(self, query: str) -> List[float]:
        if not query:
            return self._mock_embed("")

        if self.resolved_backend == "gemini" and self.client is not None:
            try:
                return self._embed_gemini([query], task_type="RETRIEVAL_QUERY")[0]
            except Exception as e:
                logger.warning("Gemini query embedding failed (%s); falling back to local backend.", e)

        if self.resolved_backend == "sentence_transformers" and self._st_model is not None:
            arr = self._st_model.encode([query], normalize_embeddings=True)
            return np.asarray(arr, dtype=np.float32)[0].tolist()

        if self.lsa_embedder is not None and self.lsa_embedder.fitted:
            return self.lsa_embedder.encode([query])[0]

        return self._mock_embed(query)

    def semantic_pair_score(self, query: str, text: str) -> Optional[float]:
        """Return direct semantic cosine similarity when a local TF-IDF/LSA model is loaded."""
        if self.lsa_embedder is not None and self.lsa_embedder.fitted:
            return self.lsa_embedder.tfidf_cosine(query, text)
        return None

    @staticmethod
    def _mock_embed(text: str, dim: int = 128) -> List[float]:
        """Legacy deterministic hash vector used only when no API/neural/LSA model is available."""
        vec = [0.0] * dim
        tokens = text.lower().split()
        for i, word in enumerate(tokens):
            h = int(hashlib.md5(word.encode()).hexdigest(), 16)
            idx = h % dim
            vec[idx] += 1.0 / (1.0 + (i % 5))
        norm = math.sqrt(sum(v * v for v in vec))
        if norm > 0:
            vec = [v / norm for v in vec]
        else:
            vec[0] = 1.0
        return vec


# Compatibility alias
Embedder = GeminiEmbedder

