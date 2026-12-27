"""Metrics calculator for Hit@K, MRR, and multi-hop/cross-doc retrieval coverage."""

from typing import List, Dict, Any


class RetrievalEvaluator:
    @staticmethod
    def _required_clauses(case: Dict[str, Any]) -> List[str]:
        clauses = case.get("expected_clauses")
        if clauses:
            return [c.lower() for c in clauses if c]
        primary = case.get("expected_clause", "")
        return [primary.lower()] if primary else []

    @staticmethod
    def evaluate(eval_cases: List[Dict[str, Any]], retrieved_per_case: List[List[str]]) -> Dict[str, Any]:
        hit_at_1 = 0
        hit_at_3 = 0
        hit_at_5 = 0
        reciprocal_ranks = []

        multi_hop_total = 0
        multi_hop_all_found = 0
        by_type_acc: Dict[str, Dict[str, float]] = {}

        total_answerable = 0
        for case, hits in zip(eval_cases, retrieved_per_case):
            if not case.get("is_answerable", True):
                continue
            total_answerable += 1
            clause = case.get("expected_clause", "").lower()
            required = RetrievalEvaluator._required_clauses(case)
            qtype = case.get("query_type", "single_doc")
            bucket = by_type_acc.setdefault(qtype, {"count": 0, "hit_at_1": 0, "hit_at_5": 0, "mrr_sum": 0.0, "all_clauses_hit": 0})
            bucket["count"] += 1

            found_rank = None
            for r, hit_text in enumerate(hits, start=1):
                if clause and clause in hit_text.lower():
                    found_rank = r
                    break

            joined_hits = "\n".join(hits).lower()
            all_required_present = bool(required) and all(req in joined_hits for req in required)
            if all_required_present:
                bucket["all_clauses_hit"] += 1
            if len(required) > 1:
                multi_hop_total += 1
                if all_required_present:
                    multi_hop_all_found += 1

            if found_rank is not None:
                if found_rank <= 1:
                    hit_at_1 += 1
                    bucket["hit_at_1"] += 1
                if found_rank <= 3:
                    hit_at_3 += 1
                if found_rank <= 5:
                    hit_at_5 += 1
                    bucket["hit_at_5"] += 1
                rr = 1.0 / found_rank
                reciprocal_ranks.append(rr)
                bucket["mrr_sum"] += rr
            else:
                reciprocal_ranks.append(0.0)

        n = max(1, total_answerable)
        by_query_type = {
            qtype: {
                "count": int(b["count"]),
                "hit_at_1": round(b["hit_at_1"] / max(1, b["count"]), 4),
                "hit_at_5": round(b["hit_at_5"] / max(1, b["count"]), 4),
                "mrr": round(b["mrr_sum"] / max(1, b["count"]), 4),
                "all_clauses_recall": round(b["all_clauses_hit"] / max(1, b["count"]), 4),
            }
            for qtype, b in by_type_acc.items()
        }

        return {
            "hit_at_1": hit_at_1 / n,
            "hit_at_3": hit_at_3 / n,
            "hit_at_5": hit_at_5 / n,
            "mrr": sum(reciprocal_ranks) / n,
            "multi_hop_recall": (multi_hop_all_found / multi_hop_total) if multi_hop_total else 1.0,
            "by_query_type": by_query_type,
        }
