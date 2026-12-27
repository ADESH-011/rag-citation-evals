"""Automated failure mode classification and diagnostics."""

from dataclasses import dataclass
from typing import List, Dict, Any, Optional

@dataclass
class FailureRecord:
    case_id: str
    query: str
    failure_type: str
    details: str

class FailureClassifier:
    @staticmethod
    def classify(case: Dict[str, Any], retrieved_chunks: List[str], answer: str, is_refused: bool, is_valid_citation: bool) -> Optional[FailureRecord]:
        cid = case["case_id"]
        q = case["query"]
        expected_clause = case.get("expected_clause", "").lower()

        if not case.get("is_answerable", True):
            if not is_refused:
                return FailureRecord(cid, q, "MISSED_REFUSAL", "Answered unanswerable query.")
            return None

        if is_refused:
            return FailureRecord(cid, q, "FALSE_REFUSAL", "Refused an answerable question.")

        required = [c.lower() for c in (case.get("expected_clauses") or [expected_clause]) if c]
        combined = "\n".join(retrieved_chunks).lower()
        missing = [req for req in required if req not in combined]
        if missing:
            return FailureRecord(cid, q, "RETRIEVAL_MISS", f"Expected clause(s) {missing} not in top chunks.")

        if not is_valid_citation:
            return FailureRecord(cid, q, "CITATION_ERROR", "Answer contains unverified citation IDs.")
        return None
