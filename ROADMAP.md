# RAG Citation Evals — Roadmap

## Execution Plan (31-Day Milestone Target: Nov 13 – Dec 13, 2026)

### Week 1-2 (Nov 13-22)
- [x] Core ingestion, hybrid BM25+Vector retrieval, reranking, citation verifier, Streamlit demo, security, observability

### Week 3 (Nov 23-26)
- [x] HyDE, contextual sentence compression, hallucination grading, sharded index
- [x] Synthetic QA eval, multi-hop reasoner, 8-bit quantizer, Prometheus exporter
- [x] Calibration metrics (ECE/Brier), RRF k-tuner, GoldenSetAuditor, AlertRuleEngine

### Week 4 & Hardening Pass (Nov 27 – Dec 27)
- [x] Upgraded corpus from 1 `.txt` file (`7` chunks) to 5 multi-page PDFs + handbook (`56` pages, `81` chunks) with header/footer stripping and Markdown table reconstruction
- [x] Replaced JSON brute-force cosine search with L2-normalized FAISS (`IndexFlatIP`) + NumPy fallback
- [x] Expanded `golden_set.jsonl` to `100` cases (`table_lookup`, `multi_hop`, `cross_doc`, hard near-miss `unanswerable`)
- [x] Added multi-backend embedder (Gemini API, optional `sentence-transformers`, fitted offline TF-IDF+LSA), 4-signal reranker, 5-fold CV refusal gate, and claim-level `FaithfulnessJudge`
- [x] Wired `PIIScrubber`, `SecurityGuardrail`, `QueryRouter`, `OutputGuard`, `ConfidenceScorer`, `MetricsAggregator`, `AlertRuleEngine`, and `HealthChecker` into `RAGApiServer`, FastAPI HTTP service (`http_app.py`), and fixed Streamlit `app.py`
- [x] Pruned unused stub modules, tiny docs, orphan tests, `scripts/run_daily_25.py`, and `milestones.json`; normalized BM25 confidence scoring, locked/bounded server telemetry, and added structured logging warnings
- [x] Unified `README.md`, `eval_report.json`, `docs/ablation_results.md`, `docs/failure_analysis.md`, `latency_benchmark.json`, and CI workflow
