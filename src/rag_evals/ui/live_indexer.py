"""Live PDF/TXT/MD upload and isolated workspace indexing for interactive Streamlit sessions."""

import json
import re
import shutil
from pathlib import Path
from typing import Any, Dict, List, Tuple

from rag_evals.config import AppConfig
from rag_evals.index.bm25 import BM25Index
from rag_evals.index.cache import EmbeddingCache
from rag_evals.index.embedder import GeminiEmbedder
from rag_evals.index.vector_store import VectorStore
from rag_evals.ingest.chunker import Chunker
from rag_evals.ingest.loader import DocumentLoader

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".md"}


def sanitize_filename(filename: str) -> str:
    """Strip directory components and keep only safe filename characters."""
    base = Path(filename).name
    stem = re.sub(r"[^a-zA-Z0-9._-]", "_", base).lstrip(".")
    return stem or "uploaded.txt"


def ingest_uploaded_files(
    files: List[Tuple[str, bytes]],
    workspace_dir: Path,
    base_config: AppConfig | None = None,
    include_existing: bool = True,
) -> Dict[str, Any]:
    """Save uploaded documents into an isolated workspace and build fresh BM25 + FAISS/LSA indexes."""
    if not files:
        raise ValueError("No files provided for live indexing.")

    src_cfg = base_config or AppConfig()
    ws = Path(workspace_dir)
    raw_dir = ws / "raw"
    proc_dir = ws / "processed"
    idx_dir = ws / "index"
    eval_dir = src_cfg.eval_dir

    for d in (raw_dir, proc_dir, idx_dir):
        d.mkdir(parents=True, exist_ok=True)

    if include_existing and src_cfg.raw_data_dir.is_dir():
        for existing in sorted(src_cfg.raw_data_dir.iterdir()):
            if existing.is_file() and existing.suffix.lower() in ALLOWED_EXTENSIONS:
                shutil.copy2(existing, raw_dir / existing.name)

    saved_uploads: List[str] = []
    for orig_name, content in files:
        safe_name = sanitize_filename(orig_name)
        ext = Path(safe_name).suffix.lower()
        if ext not in ALLOWED_EXTENSIONS:
            raise ValueError(f"Unsupported file type '{ext}' for {orig_name}. Allowed: .pdf, .txt, .md")
        target = raw_dir / safe_name
        target.write_bytes(content)
        saved_uploads.append(safe_name)

    ws_cfg = AppConfig(
        gemini_api_key=src_cfg.gemini_api_key,
        embedding_backend=src_cfg.embedding_backend,
        embedding_model=src_cfg.embedding_model,
        embedding_output_dim=src_cfg.embedding_output_dim,
        local_embedding_model=src_cfg.local_embedding_model,
        generation_model=src_cfg.generation_model,
        reranker_backend=src_cfg.reranker_backend,
        reranker_model=src_cfg.reranker_model,
        refusal_min_idf_coverage=src_cfg.refusal_min_idf_coverage,
        refusal_min_tfidf_cosine=src_cfg.refusal_min_tfidf_cosine,
        chunk_size_tokens=src_cfg.chunk_size_tokens,
        chunk_overlap_tokens=src_cfg.chunk_overlap_tokens,
        top_k_retrieve=src_cfg.top_k_retrieve,
        top_n_rerank=src_cfg.top_n_rerank,
        use_hybrid=src_cfg.use_hybrid,
        use_reranker=src_cfg.use_reranker,
        raw_data_dir=raw_dir,
        processed_data_dir=proc_dir,
        index_dir=idx_dir,
        eval_dir=eval_dir,
    )

    all_files = sorted(p for p in raw_dir.iterdir() if p.is_file() and p.suffix.lower() in ALLOWED_EXTENSIONS)
    chunker = Chunker(
        target_chunk_tokens=ws_cfg.chunk_size_tokens,
        overlap_tokens=ws_cfg.chunk_overlap_tokens,
    )

    total_pages = 0
    all_chunks = []
    for fp in all_files:
        docs = DocumentLoader.load_file(fp)
        total_pages += len(docs)
        for d in docs:
            all_chunks.extend(chunker.split_document(d))

    if not all_chunks:
        raise RuntimeError("No extractable text was found in the uploaded documents.")

    chunks_path = proc_dir / "chunks.jsonl"
    with open(chunks_path, "w", encoding="utf-8") as f:
        for c in all_chunks:
            f.write(
                json.dumps({
                    "chunk_id": c.chunk_id,
                    "text": c.text,
                    "token_count": c.token_count,
                    "metadata": c.metadata,
                })
                + "\n"
            )

    chunk_ids = [c.chunk_id for c in all_chunks]
    texts = [c.text for c in all_chunks]
    metadata_list = [{**c.metadata, "text": c.text} for c in all_chunks]

    bm25 = BM25Index()
    bm25.build(chunk_ids, texts)
    bm25.save(idx_dir / "bm25.json")

    embedder = GeminiEmbedder(ws_cfg)
    if embedder.resolved_backend in ("mock", "lsa"):
        embedder.fit_local(texts, save_path=idx_dir / "lsa_embedder.joblib")

    cache = EmbeddingCache(idx_dir / "embedding_cache.sqlite3")
    model_key = embedder.model_identifier
    titles = [m.get("section_title", "") for m in metadata_list]
    vectors: List[List[float]] = []
    for txt, title in zip(texts, titles):
        cached = cache.get(txt, model_key)
        if cached is None:
            cached = embedder.embed_documents([txt], titles=[title])[0]
            cache.put(txt, model_key, cached)
        vectors.append(cached)

    vstore = VectorStore()
    vstore.add_batch(chunk_ids, vectors, metadata_list)
    vstore.save(idx_dir / "vector_store.json")

    return {
        "files_uploaded": saved_uploads,
        "total_documents": len(all_files),
        "total_pages": total_pages,
        "total_chunks": len(all_chunks),
        "embedder_backend": embedder.resolved_backend,
        "vector_backend": vstore.backend,
        "config": ws_cfg,
    }
