# Changelog

All notable changes to the RAG Citation Evals repository.

## [0.6.0] - 2026-12-26

### Added
- 5 reproducible multi-page university policy/syllabus PDFs (`52` PDF pages / `56` total pages, `17,239` words, `81` chunks) with repeating header/footer stripping and wrapped PDF table reconstruction into Markdown pipe tables
- FAISS `IndexFlatIP` vector store backend (`.faiss` persistence + vectorized NumPy cosine fallback) and leak-free SQLite `EmbeddingCache`
- Expanded `golden_set.jsonl` (`60` → `100` cases) with `table_lookup`, `multi_hop`, `cross_doc`, and hard near-miss `unanswerable` queries plus `by_query_type` and `multi_hop_recall` metrics
- Multi-backend `GeminiEmbedder` (Gemini `task_type` / `gemini-embedding-2` prefixes, optional `sentence-transformers`, fitted word+char TF-IDF/LSA offline default)
- 4-signal `CrossEncoderReranker` (with optional neural `CrossEncoder`), 5-fold CV calibrated refusal gate (`scripts/calibrate_thresholds.py`), and claim-level `FaithfulnessJudge`
- FastAPI HTTP service (`src/rag_evals/api/http_app.py`: `/query`, `/health`, `/metrics`, `/eval-report`) backed by fully wired `RAGApiServer` (PII scrubbing, prompt-injection blocking, query routing, output guard, live confidence, metrics, and alerting)

### Changed & Removed
- Pruned unused scaffold modules (`73` unreachable stubs under `src/rag_evals/`), redundant tiny docs (`18` files including `docs/troubleshooting.md`), orphan tests, `scripts/run_daily_25.py`, and `milestones.json`
- Removed dead `SAMPLE_URL` in `scripts/fetch_corpus.py`, stripped decorative emojis from `app.py`, and labeled the "Northbridge University" PDFs honestly as a synthetic benchmark corpus in `README.md`

### Fixed
- Normalized raw BM25 scores (`> 1.0`) in `ConfidenceScorer.calculate`, added `threading.Lock` and bounded `deque(maxlen=1000)` telemetry windows in `RAGApiServer` / `MetricsAggregator`, and replaced silent `except Exception:` blocks with structured `logging` warnings
- Syntax error (literal `\n`) and hardcoded `"98.4% | PASSED"` badge in `app.py`; added Live Telemetry tab
- Hardcoded ablation conclusion string in `scripts/run_ablations.py` (now computed dynamically from measured tables)
- `HealthChecker` now checks `data/raw` alongside legacy `data/corpus` and computes real `"healthy"` vs `"degraded"` status
- Realigned `README.md`, `eval_report.json`, `latency_benchmark.json`, and `pyproject.toml` (`0.6.0`) to a single unified 100-case benchmark run

## [0.5.0] - 2026-11-26

### Added
- Calibration metrics (ECE, Brier score), context precision, release metric gates
- QueryRewriter academic acronym expander, ScoreNormalizer, and RRFTuner
- MetricsAggregator, AlertRuleEngine, GoldenSetAuditor, and CitationSpanExtractor
- BatchPipelineRunner and Streamlit KPI dashboard builder

## [0.4.5] - 2026-11-24

### Added
- Synthetic QA evaluation case generation, weighted ensemble retriever, multi-hop reasoner, and 8-bit scalar quantizer
