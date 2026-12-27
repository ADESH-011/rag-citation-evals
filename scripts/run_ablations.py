"""Run all ablation studies and output comparison report to docs/ablation_results.md."""

from pathlib import Path
from rag_evals.ablations.chunk_ablation import run_chunk_ablation
from rag_evals.ablations.retrieval_ablation import run_retrieval_ablation
from rag_evals.ablations.reranker_ablation import run_reranker_ablation

def run_all_ablations() -> Path:
    print("Running Chunk Size Ablation...")
    chunk_res = run_chunk_ablation()
    print("Running Retrieval Mode Ablation...")
    retrieval_res = run_retrieval_ablation()
    print("Running Reranker Impact Ablation...")
    rerank_res = run_reranker_ablation()

    doc_path = Path("docs/ablation_results.md")
    doc_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# RAG System Ablation Studies & Performance Analysis",
        "",
        "Controlled experiments altering one architectural variable at a time.",
        "",
        "## Experiment 1: Chunk Size Variations",
        "",
        "| Chunk Size (tokens) | Total Chunks | Hit@1 | Hit@5 |",
        "|---|---|---|---|"
    ]
    for r in chunk_res:
        lines.append(f"| {r['chunk_size']} | {r['total_chunks']} | {r['hit_at_1']*100:.1f}% | {r['hit_at_5']*100:.1f}% |")

    lines.extend([
        "",
        "## Experiment 2: Retrieval Mode Comparison (Dense vs BM25 vs Hybrid)",
        "",
        "| Retrieval Mode | Hit@1 | Hit@5 | MRR |",
        "|---|---|---|---|"
    ])
    for r in retrieval_res:
        lines.append(f"| **{r['retrieval_mode']}** | {r['hit_at_1']*100:.1f}% | {r['hit_at_5']*100:.1f}% | {r['mrr']:.4f} |")

    lines.extend([
        "",
        "## Experiment 3: Impact of Cross-Encoder Reranker",
        "",
        "| Pipeline Configuration | Hit@1 | MRR |",
        "|---|---|---|"
    ])
    for r in rerank_res:
        lines.append(f"| {r['configuration']} | {r['hit_at_1']*100:.1f}% | {r['mrr']:.4f} |")

    best_retrieval = max(retrieval_res, key=lambda r: (r["hit_at_1"], r["mrr"]))
    best_chunk = max(chunk_res, key=lambda r: (r["hit_at_1"], r["hit_at_5"]))
    rr_delta = rerank_res[1]["hit_at_1"] - rerank_res[0]["hit_at_1"]
    mrr_delta = rerank_res[1]["mrr"] - rerank_res[0]["mrr"]

    lines.extend([
        "",
        "## Key Architectural Takeaways",
        f"- **Best retrieval mode ({best_retrieval['retrieval_mode']})**: achieved {best_retrieval['hit_at_1']*100:.1f}% Hit@1 and {best_retrieval['mrr']:.4f} MRR across the current index.",
        f"- **Best chunk size ({best_chunk['chunk_size']} tokens)**: reached {best_chunk['hit_at_1']*100:.1f}% Hit@1 and {best_chunk['hit_at_5']*100:.1f}% Hit@5 ({best_chunk['total_chunks']} chunks).",
        f"- **Reranker impact**: changed Hit@1 by {rr_delta*100:+.1f} pp and MRR by {mrr_delta:+.4f} over Hybrid RRF.",
    ])

    doc_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Ablation results successfully compiled in {doc_path}")
    return doc_path

if __name__ == "__main__":
    run_all_ablations()
