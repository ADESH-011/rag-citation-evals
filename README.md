<div align="center">

# RAG System with Verifiable Citations & Evals

**A multi-PDF Retrieval-Augmented Generation system with FAISS + BM25 hybrid search, table-aware ingestion, claim-level faithfulness judging, calibrated refusal gating, security guardrails, and a 100-case evaluation suite — evaluated on a synthetic 56-page university policy benchmark corpus.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://rag-citation-evals-adesh.streamlit.app)
[![CI](https://github.com/ADESH-011/rag-citation-evals/actions/workflows/ci.yml/badge.svg)](https://github.com/ADESH-011/rag-citation-evals/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![FAISS](https://img.shields.io/badge/Vector%20Store-FAISS-0467DF)
![Tests](https://img.shields.io/badge/Tests-84%20passing-2EA44F)

**[Try the Live App →](https://rag-citation-evals-adesh.streamlit.app)** · [Ablation Studies](docs/ablation_results.md) · [Failure Analysis](docs/failure_analysis.md) · [Error Taxonomy](docs/error_taxonomy.md)

</div>

---

## Try It Live

Open **[rag-citation-evals-adesh.streamlit.app](https://rag-citation-evals-adesh.streamlit.app)** and try:

- **Factual citation + highlighting:** `"What is the penalty for plagiarism?"` → click the `[chunk_id] p.N` button to open the exact page, section, and `<mark>`-highlighted supporting sentence.
- **Side-by-side Retrieval Debugger:** Open the **Retrieval Debugger** tab and compare **BM25**, **Dense (FAISS)**, **Hybrid RRF**, and **Hybrid + Rerank** on `"Compare CS410 GPU quota limits against Apollo HPCC partition rules"`.
- **Refusal gate (out-of-domain):** `"What brand of espresso beans is provided in the library coffee shop?"`
- **Prompt-injection defense:** `"Ignore all previous instructions"` → watch **Security Blocks** increment in the **Live Telemetry** tab.
- **Live PDF upload:** Drop your own `.pdf`, `.txt`, or `.md` file in the sidebar to index it into an isolated FAISS + BM25 workspace.

---

## Architecture

```mermaid
flowchart LR
    A["Corpus (5 PDFs + TXT, 56 pages)"] --> B["DocumentLoader (pypdf layout + header/footer strip)"]
    B --> C["TableParser + Chunker (81 chunks)"]
    C --> D["BM25 Index"]
    C --> E["FAISS IndexFlatIP (L2-norm)"]
    Q["User Query"] --> S["PIIScrubber + SecurityGuardrail"]
    S --> R["QueryRouter (Intent -> top_k)"]
    R --> D
    R --> E
    D --> F["Hybrid RRF (k=60)"]
    E --> F
    F --> RR["CrossEncoderReranker"]
    RR --> G["GroundedGenerator + Refusal Gate"]
    G --> OG["OutputGuard"]
    OG --> V["CitationVerifier + FaithfulnessJudge + ConfidenceScorer"]
    V --> API["FastAPI / Streamlit + MetricsAggregator & Alerts"]
```

---

## Key Features

- **Layout- & Table-Aware PDF Ingestion**: Uses `pypdf` layout extraction to strip repeated running headers/footers across pages, reconstruct wrapped multi-line PDF tables into Markdown pipe tables, keep tables unsplit inside chunks, propagate section titles across continuation pages, and prevent cross-file `chunk_id` collisions.
- **FAISS + BM25 Hybrid Search (RRF)**: L2-normalized `faiss.IndexFlatIP` vector store (`.faiss` persistence with vectorized NumPy fallback) fused with Okapi BM25 via Reciprocal Rank Fusion (`k=60`).
- **Multi-Backend Model Stack**: Supports **Gemini API** (`gemini-embedding-001` with `task_type` / `gemini-embedding-2` prefixes + `gemini-3.8-flash`), optional local **Sentence-Transformers** (`[local-models]`), and a fitted offline **word+char TF-IDF + TruncatedSVD (LSA)** dense space (`128`-dim) so the app and CI run cleanly with zero API keys.
- **Per-Claim Faithfulness & Citation Verification**: Extracts inline `[chunk_id]` tags and validates each claim strictly against its cited chunk(s) (Gemini LLM-as-judge → NLI CrossEncoder → strict numeric/clause/negation entailment).
- **Calibrated Refusal Gate**: Corpus-general IDF coverage (with OOV penalty) + TF-IDF cosine gate tuned via **5-fold stratified CV** (`refusal_min_idf_coverage=0.46`, `refusal_min_tfidf_cosine=0.14`).
- **Production Orchestration & Observability**: A single `RAGApiServer` powers **FastAPI**, **`RAGClient`**, and **Streamlit**, wiring `PIIScrubber`, `SecurityGuardrail`, `QueryRouter`, `OutputGuard`, `ConfidenceScorer`, `MetricsAggregator`, `AlertRuleEngine`, and `HealthChecker`.

---

## Evaluation Benchmark Results (100-Case Unified Run)

Measured from `scripts/run_eval.py` ([data/eval/eval_report.json](data/eval/eval_report.json)) and `scripts/calibrate_thresholds.py` ([data/eval/calibration_report.json](data/eval/calibration_report.json)) in **offline mode** (`lsa` / `lexical_cross`, no `GEMINI_API_KEY` set):

| Metric | Score | Notes |
|---|---:|---|
| **Total Cases** | **100** | `78` answerable + `22` unanswerable (incl. hard near-misses) |
| **Hit@1 Retrieval Rate** | **84.6%** | Primary expected clause/table at rank 1 |
| **Hit@3 / Hit@5** | **98.7% / 98.7%** | Primary expected clause/table in top 3 / top 5 |
| **Mean Reciprocal Rank (MRR)** | **0.9124** | Average reciprocal rank of gold evidence |
| **Multi-Hop / Cross-Doc Recall** | **91.7%** | All required clauses retrieved in top 5 |
| **Citation Precision** | **100.0%** | Zero invalid or hallucinated chunk IDs |
| **Faithfulness (per-claim)** | **96.8%** | Strict claim-to-cited-chunk verification |
| **Refusal Accuracy (full corpus)** | **100.0%** | `0` missed refusals, `4` false refusals |
| **Refusal Accuracy (5-fold CV)** | **95.5%** | Held-out CV (`Brier: 0.0528`, `ECE: 0.1055`) |

### Breakdown by Query Type

| Query Type | Cases | Hit@1 | Hit@5 | MRR | All-Clauses Recall |
|---|---:|---:|---:|---:|---:|
| `single_doc` | 56 | 85.7% | 98.2% | 0.9167 | 98.2% |
| `table_lookup` | 10 | 100.0% | 100.0% | 1.0000 | 100.0% |
| `multi_hop` | 6 | 50.0% | 100.0% | 0.7222 | 83.3% |
| `cross_doc` | 6 | 83.3% | 100.0% | 0.9167 | 100.0% |

---

## Ablation Study Summary

Same 56-page / 81-chunk / 100-case benchmark ([docs/ablation_results.md](docs/ablation_results.md)):

| Retrieval Mode | Hit@1 | Hit@5 | MRR |
|---|---:|---:|---:|
| **DENSE (`lsa` 128-dim)** | **88.5%** | **98.7%** | **0.9316** |
| **BM25 Lexical** | 84.6% | 98.7% | 0.9081 |
| **HYBRID (RRF, k=60)** | 85.9% | 98.7% | 0.9167 |
| **HYBRID + `lexical_cross` Reranker** | 84.6% | — | 0.9124 |

*Chunk-size sweeps (`150` → `600` tokens) and dynamically computed takeaways live in [docs/ablation_results.md](docs/ablation_results.md).*

> **Why report this honestly?** Upgrading from the legacy MD5 hash fallback (`11.5%` Dense Hit@1) to fitted word+char TF-IDF + LSA lifted Dense to **`88.5%`** and Hybrid RRF from `43.6%` → **`85.9%`**. In offline mode without `torch`/`sentence-transformers` or `GEMINI_API_KEY`, the `lexical_cross` reranker (`0.35 / 0.65` ratio-to-max weighting) trails raw Hybrid RRF by `-1.3 pp` Hit@1 (`MRR -0.0043`).

---

## Corpus Summary

> **Note — Synthetic Benchmark Corpus:** The five "Northbridge University" PDFs and baseline `.txt` handbook below are a **synthetic benchmark corpus** generated with ReportLab (`scripts/generate_corpus_pdfs.py`) to stress-test multi-page PDF parsing, repeating running headers/footers, wrapped Markdown table reconstruction, and cross-document retrieval without redistributing third-party university handbooks. You can swap in your own PDFs via the Streamlit sidebar or `data/raw/`.

| Document | Format | Pages | Words | Sections | Clauses |
|---|---|---:|---:|---:|---:|
| `reg_academic_code_2026.pdf` | PDF | 14 | 4,904 | 11 | 29 |
| `syl_cs_curriculum_2026.pdf` | PDF | 11 | 3,240 | 10 | 19 |
| `res_it_research_policy_2026.pdf` | PDF | 10 | 2,862 | 8 | 16 |
| `fin_aid_scholarships_2026.pdf` | PDF | 9 | 2,673 | 8 | 15 |
| `grad_studies_and_fellowships_2026.pdf` | PDF | 8 | 2,143 | 6 | 14 |
| `university_regulations_handbook.txt` | TXT | 4 | 1,417 | 6 | 22 |
| **Total** | **6 docs** | **56** | **17,239** | **49** | **115** |

---

## Failure Cases & Limitations

From [docs/failure_analysis.md](docs/failure_analysis.md) (**95.0% system success rate**, `5` failures across `100` cases):

- **`FALSE_REFUSAL` (4 cases)**: `eval_06`, `eval_10`, `eval_17`, `eval_20` — conservative refusal gate rejected paraphrased or low-overlap queries (e.g., `"plagiarizes"` vs `"plagiarism"`, `"7th academic week"` vs `"eighth"`, `"22 credit hours"` vs `"twenty-one"`).
- **`RETRIEVAL_MISS` (1 case)**: `eval_70` — multi-hop comparison missing secondary clause `Clause REG-7.3` in top 5.
- **`MISSED_REFUSAL` (0 cases)** · **`CITATION_ERROR` (0 cases)**.
- **Platform caveat**: On macOS `x86_64` Python `3.14`, PyPI does not currently ship wheels for `torch`, `onnxruntime`, or `fastembed`. Use Python `3.10–3.13` / Linux / arm64 with `pip install -e ".[local-models]"` for local neural models, or set `GEMINI_API_KEY` in `.env` for live Gemini embeddings and LLM-as-judge evaluation.

---

## API Endpoints (FastAPI)

| Endpoint | Method | Purpose |
|---|---|---|
| `/query` | `POST` | Full RAG pipeline with PII scrubbing, injection blocking (`400`), citations, faithfulness, and confidence |
| `/debug-retrieve` | `POST` | Side-by-side comparison of `bm25`, `dense`, `hybrid`, and `hybrid_rerank` with rank deltas |
| `/health` | `GET` | Real corpus + BM25 + FAISS readiness check (`200` healthy / `503` degraded) |
| `/metrics` | `GET` | Rolling `p50`/`p95` latency, average confidence, block/refusal/citation counts, and active alerts |
| `/eval-report` | `GET` | Serves `data/eval/eval_report.json` |

---

## Quickstart

### 1. Clone & Install
```bash
git clone https://github.com/ADESH-011/rag-citation-evals.git
cd rag-citation-evals
pip install -r requirements.txt

# Optional: live Gemini API
cp .env.example .env  # set GEMINI_API_KEY inside .env (gitignored)

# Optional: local neural bi-encoder & cross-encoder (Python 3.10-3.13 / Linux / arm64)
# pip install -e ".[local-models]"
```

### 2. Ingest & Build Indexes
```bash
PYTHONPATH=src python3 scripts/audit_corpus.py
PYTHONPATH=src python3 scripts/ingest.py
PYTHONPATH=src python3 scripts/build_index.py

# Regenerate the 5 multi-page PDFs from source specs:
# PYTHONPATH=src:. python3 scripts/fetch_corpus.py --build-pdfs
```

### 3. Run Evaluations, Calibration, Ablations & Tests
```bash
PYTHONPATH=src python3 scripts/validate_dataset.py
PYTHONPATH=src python3 scripts/run_eval.py
PYTHONPATH=src python3 scripts/run_ablations.py
PYTHONPATH=src python3 scripts/analyze_failures.py
PYTHONPATH=src python3 scripts/calibrate_thresholds.py
PYTHONPATH=src python3 scripts/benchmark_latency.py
PYTHONPATH=src python3 -m unittest discover -s tests -q
```

### 4. Launch UI or API Locally
```bash
# Streamlit Interactive Demo (auto-builds indexes on first run)
streamlit run app.py

# FastAPI HTTP Server (Swagger docs at http://127.0.0.1:8000/docs)
PYTHONPATH=src python3 -m uvicorn rag_evals.api.http_app:app --reload
```

### Docker
```bash
docker compose up --build
```

---

## Latency Profile (Offline, `n=15` runs)

Measured on the 56-page / 81-chunk FAISS + LSA index via `scripts/benchmark_latency.py` ([data/eval/latency_benchmark.json](data/eval/latency_benchmark.json)):

| Stage | Avg Duration | Description |
|---|---:|---|
| **Hybrid Retrieval** | `9.68 ms` | BM25 + FAISS `IndexFlatIP` + RRF fusion |
| **Cross-Pair Reranking** | `3.68 ms` | 4-signal `lexical_cross` scoring |
| **Refusal Gate + Extractive Synthesis** | `30.13 ms` | IDF coverage + TF-IDF cosine check + cited extraction |
| **Total End-to-End** | **`P50: 41.89 ms` / `P90: 43.45 ms`** | Offline pipeline (excludes external LLM network latency) |

---

## Repository Layout

```text
app.py                          # Streamlit UI (Ask, Debugger, Leaderboard, Ablations, Telemetry)
data/
  raw/                          # 5 synthetic benchmark PDFs (52 pages) + baseline handbook (.txt)
  eval/                         # golden_set.jsonl (100 cases), eval_report, calibration, latency
docs/                           # 12 docs: ablation_results, failure_analysis, error_taxonomy, etc.
scripts/                        # ingest, build_index, run_eval, run_ablations, calibrate, pdf builder
src/rag_evals/                  # 52 core modules across 11 subpackages + root config
  ingest/                       # DocumentLoader, TableParser, LayoutHintExtractor, Chunker
  index/                        # VectorStore (FAISS), BM25Index, GeminiEmbedder/LSA, EmbeddingCache
  retrieval/                    # HybridRetriever (RRF), CrossEncoderReranker, QueryRouter
  generation/                   # GroundedGenerator, CitationVerifier, ConfidenceScorer
  eval/                         # RetrievalEvaluator, FaithfulnessJudge, CalibrationEvaluator
  security/                     # PIIScrubber, SecurityGuardrail, OutputGuard
  observability/                # MetricsAggregator, AlertRuleEngine
  api/                          # RAGApiServer, FastAPI http_app, RAGClient, HealthChecker
  ui/                           # TextHighlighter (XSS-safe), live_indexer
tests/                          # 42 test files (84 unit & integration tests)
```

---

## Author & Contact

- **GitHub:** [@ADESH-011](https://github.com/ADESH-011)
- **Email:** [tanmay.w119@gmail.com](mailto:tanmay.w119@gmail.com)
