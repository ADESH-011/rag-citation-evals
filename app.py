"""Interactive Streamlit Demo for RAG with Live Upload, Highlighted Citations, Retrieval Debugger & Telemetry."""

import json
import sys
import uuid
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parent / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

import streamlit as st

from rag_evals.api.schemas import QueryRequest
from rag_evals.api.server import RAGApiServer
from rag_evals.config import load_config
from rag_evals.retrieval.reranker import extract_content_terms
from rag_evals.ui.highlighter import TextHighlighter
from rag_evals.ui.live_indexer import ingest_uploaded_files

st.set_page_config(page_title="RAG Citation & Evals System", layout="wide")
st.title("RAG Academic Assistant with Verifiable Citations")


@st.cache_resource
def get_default_server() -> RAGApiServer:
    cfg = load_config()
    needs_ingest = not (cfg.processed_data_dir / "chunks.jsonl").is_file()
    needs_index = not (cfg.index_dir / "bm25.json").is_file() or not (cfg.index_dir / "vector_store.json").is_file()
    if needs_ingest or needs_index:
        from scripts.build_index import build_all_indexes
        from scripts.ingest import run_ingestion

        if needs_ingest:
            run_ingestion()
        build_all_indexes()
    return RAGApiServer(cfg)


if "session_id" not in st.session_state:
    st.session_state["session_id"] = uuid.uuid4().hex[:8]
if "active_server" not in st.session_state:
    st.session_state["active_server"] = None
if "index_info" not in st.session_state:
    st.session_state["index_info"] = None
if "last_response" not in st.session_state:
    st.session_state["last_response"] = None
if "selected_citation" not in st.session_state:
    st.session_state["selected_citation"] = None

# --- Sidebar: Live PDF/Document Upload & Indexing ---
with st.sidebar:
    st.header("Live Document Indexer")
    st.caption("Upload PDF, TXT, or MD files into an isolated session workspace and query them immediately.")
    uploaded = st.file_uploader(
        "Upload documents",
        type=["pdf", "txt", "md"],
        accept_multiple_files=True,
    )
    include_default = st.checkbox("Include default 56-page corpus", value=True)
    col_idx, col_rst = st.columns(2)
    if col_idx.button("Index Files", type="primary", use_container_width=True, disabled=not uploaded):
        with st.spinner("Ingesting, chunking, and rebuilding FAISS + BM25 index..."):
            try:
                file_payloads = [(uf.name, uf.getvalue()) for uf in uploaded]
                ws_dir = Path("data/uploads") / st.session_state["session_id"]
                info = ingest_uploaded_files(
                    file_payloads,
                    workspace_dir=ws_dir,
                    base_config=load_config(),
                    include_existing=include_default,
                )
                st.session_state["active_server"] = RAGApiServer(info["config"])
                st.session_state["index_info"] = info
                st.session_state["last_response"] = None
                st.session_state["selected_citation"] = None
                st.success(
                    f"Indexed {info['total_documents']} docs ({info['total_pages']} pages, {info['total_chunks']} chunks)."
                )
            except Exception as exc:
                st.error(f"Indexing failed: {exc}")

    if col_rst.button("Reset Default", use_container_width=True):
        st.session_state["active_server"] = None
        st.session_state["index_info"] = None
        st.session_state["last_response"] = None
        st.session_state["selected_citation"] = None
        st.info("Switched back to the default corpus.")

    info = st.session_state["index_info"]
    if info:
        st.markdown("---")
        st.caption(
            f"**Active Index:** Session Workspace\n\n"
            f"- Docs: `{info['total_documents']}` | Pages: `{info['total_pages']}` | Chunks: `{info['total_chunks']}`\n"
            f"- Uploaded: {', '.join(info['files_uploaded'])}\n"
            f"- Backends: `{info['embedder_backend']}` / `{info['vector_backend']}`"
        )
    else:
        st.markdown("---")
        st.caption("**Active Index:** Default 56-page corpus (6 docs, 81 chunks)")

server: RAGApiServer = st.session_state["active_server"] or get_default_server()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Ask Assistant",
    "Retrieval Debugger",
    "Benchmark Leaderboard",
    "Ablation Studies",
    "Live Telemetry",
])

# --- Tab 1: Ask Assistant with Clickable Highlighted Citations ---
with tab1:
    col1, col2 = st.columns([2, 1])
    with col2:
        retrieval_mode = st.selectbox("Mode", ["hybrid", "dense", "bm25"], index=0)
        top_k = st.slider("Top K", 1, 10, 5)
        use_reranker = st.checkbox("Use Reranker", value=True)
    with col1:
        user_query = st.text_input(
            "Question:",
            placeholder="e.g. What is the deadline to appeal an ethics decision?",
        )
        submit = st.button("Search & Answer", type="primary")

    if submit and user_query.strip():
        res = server.handle_query(
            QueryRequest(
                query=user_query,
                top_k=top_k,
                retrieval_mode=retrieval_mode,
                use_reranker=use_reranker,
            )
        )
        st.session_state["last_response"] = (user_query, res)
        st.session_state["selected_citation"] = res.citations[0].chunk_id if res.citations else None

    if st.session_state["last_response"] is not None:
        last_q, res = st.session_state["last_response"]
        if res.pii_redacted:
            st.info("PII detected in query and redacted prior to retrieval and telemetry logging.")

        if res.is_blocked:
            st.error(
                f"**Blocked by Security Guardrails**: detected {len(res.blocked_patterns)} unsafe pattern(s)."
            )
            st.write(res.answer)
        elif res.is_refusal:
            st.warning(
                f"**Refusal Triggered** | Confidence: {res.confidence * 100:.1f}% "
                f"| Intent: `{res.query_intent}` | Latency: {res.latency_ms:.1f} ms"
            )
            st.info(res.answer)
        else:
            st.markdown("### Answer")
            cite_ok = res.citation_valid and not res.invalid_citations and not res.uncited_claims
            cite_status = "PASSED" if cite_ok else ("WARN (uncited claims)" if res.citation_valid else "FAILED")
            st.caption(
                f"Confidence: {res.confidence * 100:.1f}% | "
                f"Citation Verification: {cite_status} | "
                f"Faithfulness ({res.faithfulness_backend}): {res.faithfulness_score * 100:.1f}% | "
                f"Intent: `{res.query_intent}` | Latency: {res.latency_ms:.1f} ms"
            )
            st.markdown(res.answer)

            if res.invalid_citations:
                st.error(f"Invalid citation ID(s) detected: {res.invalid_citations}")
            if res.uncited_claims:
                st.warning(f"Uncited claim(s) detected: {res.uncited_claims}")

            if res.citations:
                st.markdown("**Click a citation to inspect its highlighted source passage:**")
                btn_cols = st.columns(min(len(res.citations), 6))
                for idx, cite in enumerate(res.citations):
                    if btn_cols[idx % len(btn_cols)].button(
                        f"[{cite.chunk_id}] p.{cite.page_number}",
                        key=f"cite_btn_{cite.chunk_id}",
                    ):
                        st.session_state["selected_citation"] = cite.chunk_id

                st.markdown("---")
                st.subheader("Verified Source Citations")
                kw_list = extract_content_terms(last_q)
                selected_id = st.session_state.get("selected_citation")
                for cite in res.citations:
                    label = f"Citation [{cite.chunk_id}] — {cite.section_title} (p.{cite.page_number})"
                    with st.expander(label, expanded=(cite.chunk_id == selected_id)):
                        st.write(
                            f"**Document**: `{cite.file_name}` | **Page**: `{cite.page_number}` | "
                            f"**Section**: `{cite.section_title}`"
                        )
                        if cite.supporting_sentence:
                            st.caption("Highlighted supporting sentence:")
                            support_html = TextHighlighter.highlight_html(
                                cite.supporting_sentence,
                                kw_list,
                                supporting_sentence=cite.supporting_sentence,
                            )
                            st.markdown(support_html, unsafe_allow_html=True)
                        st.caption("Full retrieved passage:")
                        passage_html = TextHighlighter.highlight_html(
                            cite.full_text or cite.text_snippet,
                            kw_list,
                            supporting_sentence=cite.supporting_sentence,
                        )
                        st.markdown(passage_html, unsafe_allow_html=True)
            else:
                st.caption("No valid source citations were attached to this answer.")

        for alert in res.alerts:
            st.warning(f"Alert: {alert}")

# --- Tab 2: Side-by-Side Retrieval Debugger ---
with tab2:
    st.header("Side-by-Side Retrieval Debugger")
    st.caption("Compare BM25, Dense (FAISS), Hybrid RRF, and Hybrid + Rerank on the same query to inspect rank shifts.")
    dbg_col1, dbg_col2 = st.columns([3, 1])
    with dbg_col1:
        dbg_query = st.text_input(
            "Debug query:",
            value="Compare CS410 GPU quota limits against Apollo HPCC partition rules",
            key="dbg_query_input",
        )
    with dbg_col2:
        dbg_top_k = st.slider("Top K per mode", 1, 10, 5, key="dbg_top_k")

    if st.button("Compare Retrievers", type="primary") and dbg_query.strip():
        cmp_res = server.compare_retrievers(dbg_query, top_k=dbg_top_k)
        if cmp_res.get("is_blocked"):
            st.error("Blocked by Security Guardrails.")
        else:
            s1, s2, s3, s4 = st.columns(4)
            s1.metric("BM25 ∩ Dense", cmp_res["overlap_bm25_dense"])
            s2.metric("BM25-only", len(cmp_res["bm25_only"]))
            s3.metric("Dense-only", len(cmp_res["dense_only"]))
            s4.metric("Embedder / Reranker", f"{cmp_res['embedding_backend']} / {cmp_res['reranker_backend']}")

            cols = st.columns(4)
            mode_labels = [
                ("bm25", "BM25 (Sparse)"),
                ("dense", "Dense (FAISS)"),
                ("hybrid", "Hybrid (RRF k=60)"),
                ("hybrid_rerank", "Hybrid + Rerank"),
            ]
            dbg_kws = extract_content_terms(dbg_query)
            for col, (mode_key, title) in zip(cols, mode_labels):
                with col:
                    st.subheader(title)
                    for row in cmp_res["modes"][mode_key]:
                        delta = row["rerank_delta"]
                        badge = ""
                        if delta is not None:
                            badge = f" (`↑+{delta}`)" if delta > 0 else (f" (`↓{delta}`)" if delta < 0 else " (`=0`)")
                        st.markdown(
                            f"**#{row['rank']} `{row['chunk_id']}`**{badge}  \n"
                            f"Score: `{row['score']:.4f}` | `{row['file_name']}` p.`{row['page_number']}`"
                        )
                        snip_html = TextHighlighter.highlight_html(
                            row["supporting_sentence"] or row["text_snippet"],
                            dbg_kws,
                        )
                        st.markdown(snip_html, unsafe_allow_html=True)
                        st.markdown("---")

# --- Tab 3: Benchmark Leaderboard ---
with tab3:
    st.header("Benchmark Evaluation Leaderboard")
    report_file = Path("data/eval/eval_report.json")
    if report_file.is_file():
        metrics = json.loads(report_file.read_text(encoding="utf-8"))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Hit@1", f"{metrics['hit_at_1']*100:.1f}%")
        c2.metric("Hit@5", f"{metrics['hit_at_5']*100:.1f}%")
        c3.metric("MRR", f"{metrics['mrr']:.4f}")
        c4.metric("Citation Precision", f"{metrics['citation_precision']*100:.1f}%")

        c5, c6, c7, c8 = st.columns(4)
        c5.metric("Refusal Accuracy", f"{metrics.get('refusal_accuracy', 0.0)*100:.1f}%")
        c6.metric("Faithfulness", f"{metrics.get('faithfulness_score', 0.0)*100:.1f}%")
        c7.metric("Multi-Hop / Cross-Doc", f"{metrics.get('multi_hop_recall', 0.0)*100:.1f}%")
        c8.metric("Cases Evaluated", f"{metrics.get('total_cases', 0)}")

        st.caption(
            f"Backends — Embeddings: `{metrics.get('embedding_backend', 'unknown')}` | "
            f"Reranker: `{metrics.get('reranker_backend', 'unknown')}`"
        )

        by_type = metrics.get("by_query_type")
        if by_type:
            st.subheader("Breakdown by Query Type")
            rows = [{"query_type": k, **v} for k, v in by_type.items()]
            st.dataframe(rows, use_container_width=True)
    else:
        st.info("No eval_report.json found. Run `scripts/run_eval.py` first.")

# --- Tab 4: Ablation Studies ---
with tab4:
    st.header("Ablation Experiments")
    ab_file = Path("docs/ablation_results.md")
    if ab_file.is_file():
        st.markdown(ab_file.read_text(encoding="utf-8"))

# --- Tab 5: Live Telemetry ---
with tab5:
    st.header("Live Pipeline Telemetry & Health")
    health = server.health_check()
    telemetry = server.get_metrics()
    h1, h2, h3, h4 = st.columns(4)
    h1.metric("Overall Health", health["overall"].upper())
    h2.metric("Queries Served", telemetry["count"])
    h3.metric("p50 / p95 Latency", f"{telemetry['p50_ms']:.1f} / {telemetry['p95_ms']:.1f} ms")
    h4.metric("Avg Confidence", f"{telemetry['avg_confidence']*100:.1f}%")

    m1, m2, m3 = st.columns(3)
    m1.metric("Security Blocks", telemetry["blocked_count"])
    m2.metric("Refusals", telemetry["refusal_count"])
    m3.metric("Citation Failures", telemetry["failed_citation_count"])
    st.json(health)
    if telemetry["alerts"]:
        for alert in telemetry["alerts"]:
            st.warning(f"Alert: {alert}")


