"""FastAPI HTTP wrapper around RAGApiServer exposing /query, /health, /metrics, and /eval-report."""

from dataclasses import asdict
import json
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from rag_evals.api.schemas import QueryRequest
from rag_evals.api.server import RAGApiServer


class HTTPQueryPayload(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)
    top_k: int = Field(default=5, ge=1, le=20)
    retrieval_mode: Literal["hybrid", "dense", "bm25"] = "hybrid"
    use_reranker: bool = True


def create_app(server: Optional[RAGApiServer] = None) -> FastAPI:
    """Create a FastAPI app wired to a single RAGApiServer instance."""
    api = FastAPI(
        title="RAG Citation & Evals API",
        version="0.6.0",
        description="Grounded multi-PDF RAG with PII scrubbing, prompt-injection defense, citation verification, and telemetry.",
    )
    rag_server = server or RAGApiServer()

    @api.get("/health")
    def health():
        report = rag_server.health_check()
        status_code = 200 if report["overall"] == "healthy" else 503
        return JSONResponse(status_code=status_code, content=report)

    @api.get("/metrics")
    def metrics():
        return rag_server.get_metrics()

    @api.get("/eval-report")
    def eval_report():
        report_path = rag_server.config.eval_dir / "eval_report.json"
        if not report_path.is_file():
            raise HTTPException(status_code=404, detail="eval_report.json not found")
        return json.loads(report_path.read_text(encoding="utf-8"))

    @api.post("/query")
    def query(payload: HTTPQueryPayload):
        req = QueryRequest(
            query=payload.query,
            top_k=payload.top_k,
            retrieval_mode=payload.retrieval_mode,
            use_reranker=payload.use_reranker,
        )
        res = rag_server.handle_query(req)
        body = asdict(res)
        if res.is_blocked:
            return JSONResponse(status_code=400, content=body)
        return body

    @api.post("/debug-retrieve")
    def debug_retrieve(payload: HTTPQueryPayload):
        result = rag_server.compare_retrievers(payload.query, top_k=payload.top_k)
        if result.get("is_blocked"):
            return JSONResponse(status_code=400, content=result)
        return result

    return api


app = create_app()
