"""Request and response schemas for RAG HTTP API."""

from dataclasses import dataclass, field
from typing import List


@dataclass
class QueryRequest:
    query: str
    top_k: int = 5
    retrieval_mode: str = "hybrid"
    use_reranker: bool = True


@dataclass
class CitationInfo:
    chunk_id: str
    section_title: str
    file_name: str
    page_number: int
    text_snippet: str
    full_text: str = ""
    supporting_sentence: str = ""


@dataclass
class QueryResponse:
    query: str
    answer: str
    is_refusal: bool
    citations: List[CitationInfo] = field(default_factory=list)
    latency_ms: float = 0.0
    confidence: float = 0.0
    citation_valid: bool = False
    invalid_citations: List[str] = field(default_factory=list)
    uncited_claims: List[str] = field(default_factory=list)
    faithfulness_score: float = 0.0
    faithfulness_backend: str = ""
    query_intent: str = "factual"
    pii_redacted: bool = False
    is_blocked: bool = False
    blocked_patterns: List[str] = field(default_factory=list)
    alerts: List[str] = field(default_factory=list)

