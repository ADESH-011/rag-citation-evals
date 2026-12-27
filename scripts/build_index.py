"""Build both BM25 and VectorStore indexes from chunks.jsonl."""

import json
from pathlib import Path
from rag_evals.config import load_config
from rag_evals.index.bm25 import BM25Index
from rag_evals.index.vector_store import VectorStore
from rag_evals.index.embedder import GeminiEmbedder
from rag_evals.index.cache import EmbeddingCache

def build_all_indexes():
    config = load_config()
    config.ensure_directories()
    chunks_path = config.processed_data_dir / "chunks.jsonl"
    if not chunks_path.is_file():
        raise FileNotFoundError(f"Missing processed chunks: {chunks_path}")

    chunk_ids = []
    texts = []
    metadata_list = []

    with open(chunks_path, "r", encoding="utf-8") as f:
        for line in f:
            item = json.loads(line)
            chunk_ids.append(item["chunk_id"])
            texts.append(item["text"])
            meta = item["metadata"]
            meta["text"] = item["text"]
            metadata_list.append(meta)

    # 1. Build BM25
    bm25 = BM25Index()
    bm25.build(chunk_ids, texts)
    bm25_file = config.index_dir / "bm25.json"
    bm25.save(bm25_file)
    print(f"BM25 index saved: {bm25_file}")

    # 2. Build Dense Vector Store (Gemini API -> Sentence-Transformers -> fitted TF-IDF+LSA -> fallback)
    cache = EmbeddingCache(config.index_dir / "embedding_cache.sqlite3")
    embedder = GeminiEmbedder(config)
    vstore = VectorStore()

    if embedder.resolved_backend in ("mock", "lsa"):
        embedder.fit_local(texts, save_path=config.index_dir / "lsa_embedder.joblib")

    model_cache_key = embedder.model_identifier
    titles = [m.get("section_title", "") for m in metadata_list]
    vecs_by_idx: dict = {}
    uncached_indices = []
    uncached_texts = []
    uncached_titles = []
    for idx, txt in enumerate(texts):
        cached = cache.get(txt, model_cache_key)
        if cached is not None:
            vecs_by_idx[idx] = cached
        else:
            uncached_indices.append(idx)
            uncached_texts.append(txt)
            uncached_titles.append(titles[idx])

    if uncached_texts:
        batch_vecs = embedder.embed_documents(uncached_texts, titles=uncached_titles)
        for idx, txt, vec in zip(uncached_indices, uncached_texts, batch_vecs):
            cache.put(txt, model_cache_key, vec)
            vecs_by_idx[idx] = vec

    ordered_vecs = [vecs_by_idx[i] for i in range(len(chunk_ids))]
    vstore.add_batch(chunk_ids, ordered_vecs, metadata_list)

    vstore_file = config.index_dir / "vector_store.json"
    vstore.save(vstore_file)
    print(
        f"VectorStore index saved ({vstore.backend}, embedder={model_cache_key}, "
        f"{len(chunk_ids)} vectors, dim={vstore.dimension}): {vstore_file}"
    )

if __name__ == "__main__":
    build_all_indexes()
