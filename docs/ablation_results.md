# RAG System Ablation Studies & Performance Analysis

Controlled experiments altering one architectural variable at a time.

## Experiment 1: Chunk Size Variations

| Chunk Size (tokens) | Total Chunks | Hit@1 | Hit@5 |
|---|---|---|---|
| 150 | 214 | 80.8% | 100.0% |
| 300 | 108 | 82.0% | 98.7% |
| 450 | 81 | 84.6% | 98.7% |
| 600 | 57 | 88.5% | 98.7% |

## Experiment 2: Retrieval Mode Comparison (Dense vs BM25 vs Hybrid)

| Retrieval Mode | Hit@1 | Hit@5 | MRR |
|---|---|---|---|
| **DENSE** | 88.5% | 98.7% | 0.9316 |
| **BM25** | 84.6% | 98.7% | 0.9081 |
| **HYBRID** | 85.9% | 98.7% | 0.9167 |

## Experiment 3: Impact of Cross-Encoder Reranker

| Pipeline Configuration | Hit@1 | MRR |
|---|---|---|
| No Reranker (Hybrid RRF) | 85.9% | 0.9167 |
| With Reranker (Cross-Encoder) | 84.6% | 0.9124 |

## Key Architectural Takeaways
- **Best retrieval mode (DENSE)**: achieved 88.5% Hit@1 and 0.9316 MRR across the current index.
- **Best chunk size (600 tokens)**: reached 88.5% Hit@1 and 98.7% Hit@5 (57 chunks).
- **Reranker impact**: changed Hit@1 by -1.3 pp and MRR by -0.0043 over Hybrid RRF.
