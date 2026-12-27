"""Calibrate refusal thresholds via 5-fold stratified cross-validation on golden_set.jsonl."""

import json
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from sklearn.model_selection import StratifiedKFold

from rag_evals.config import load_config
from rag_evals.eval.calibration_metrics import CalibrationEvaluator
from rag_evals.generation.generator import GroundedGenerator
from rag_evals.retrieval.hybrid import HybridRetriever
from rag_evals.retrieval.reranker import CrossEncoderReranker


def _collect_features() -> Tuple[List[Dict], List[Dict[str, float]], np.ndarray]:
    config = load_config()
    cases = [json.loads(line) for line in open(config.eval_dir / "golden_set.jsonl", encoding="utf-8") if line.strip()]
    retriever = HybridRetriever(config)
    reranker = CrossEncoderReranker(top_n=config.top_n_rerank, config=config)
    generator = GroundedGenerator(config)

    signals = []
    labels = []
    for c in cases:
        raw = retriever.retrieve(c["query"], top_k=config.top_n_rerank, mode="hybrid")
        final = reranker.rerank(c["query"], raw)
        sig = generator.compute_answerability_signals(c["query"], final)
        signals.append(sig)
        labels.append(1 if c.get("is_answerable", True) else 0)

    return cases, signals, np.asarray(labels, dtype=int)


def _predict_refuse(sig: Dict[str, float], min_idf_cov: float, min_cos: float) -> bool:
    low_cov = sig["idf_coverage"] < min_idf_cov
    low_cos = sig["max_tfidf_cosine"] < min_cos
    return low_cov or (low_cos and sig["idf_coverage"] < min(0.85, min_idf_cov + 0.18))


def _answerable_prob(sig: Dict[str, float], min_idf_cov: float, min_cos: float) -> float:
    # Smooth probability centered at the decision boundary for Brier/ECE calibration reporting
    z_cov = (sig["idf_coverage"] - min_idf_cov) * 6.0
    z_cos = (sig["max_tfidf_cosine"] - min_cos) * 20.0
    z = 0.55 * z_cov + 0.45 * z_cos
    z = max(-20.0, min(20.0, z))
    return 1.0 / (1.0 + float(np.exp(-z)))


def _score_thresholds(
    signals: List[Dict[str, float]],
    labels: np.ndarray,
    idxs: np.ndarray,
    min_idf_cov: float,
    min_cos: float,
) -> Dict[str, float]:
    tp = tn = fp = fn = 0
    probs = []
    outcomes = []
    for i in idxs:
        sig = signals[int(i)]
        y = int(labels[int(i)])
        pred_answerable = not _predict_refuse(sig, min_idf_cov, min_cos)
        probs.append(_answerable_prob(sig, min_idf_cov, min_cos))
        outcomes.append(y)
        if y == 1 and pred_answerable:
            tp += 1
        elif y == 0 and not pred_answerable:
            tn += 1
        elif y == 0 and pred_answerable:
            fp += 1
        else:
            fn += 1

    tpr = tp / max(1, tp + fn)  # answerable recall
    tnr = tn / max(1, tn + fp)  # refusal accuracy
    bal_acc = 0.5 * (tpr + tnr)
    return {
        "balanced_accuracy": bal_acc,
        "answerable_recall": tpr,
        "refusal_accuracy": tnr,
        "false_refusals": fn,
        "missed_refusals": fp,
        "brier": CalibrationEvaluator.brier_score(probs, outcomes),
        "ece": CalibrationEvaluator.expected_calibration_error(probs, outcomes),
    }


def calibrate() -> Dict:
    _, signals, labels = _collect_features()
    cov_grid = [round(x, 2) for x in np.linspace(0.28, 0.56, 15)]
    cos_grid = [round(x, 3) for x in np.linspace(0.11, 0.19, 17)]

    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_preds_refuse = np.zeros(len(labels), dtype=bool)
    cv_probs = np.zeros(len(labels), dtype=float)
    fold_params = []

    for train_idx, val_idx in skf.split(np.zeros(len(labels)), labels):
        best_score = -1.0
        best_pair = (0.42, 0.14)
        for mc in cov_grid:
            for mcos in cos_grid:
                m = _score_thresholds(signals, labels, train_idx, mc, mcos)
                # Slightly favor keeping answerable recall high while maximizing balanced accuracy
                obj = m["balanced_accuracy"] + 0.05 * m["answerable_recall"]
                if obj > best_score:
                    best_score = obj
                    best_pair = (mc, mcos)
        fold_params.append(best_pair)
        for vi in val_idx:
            cv_preds_refuse[vi] = _predict_refuse(signals[int(vi)], best_pair[0], best_pair[1])
            cv_probs[vi] = _answerable_prob(signals[int(vi)], best_pair[0], best_pair[1])

    cv_tp = int(np.sum((labels == 1) & (~cv_preds_refuse)))
    cv_fn = int(np.sum((labels == 1) & cv_preds_refuse))
    cv_tn = int(np.sum((labels == 0) & cv_preds_refuse))
    cv_fp = int(np.sum((labels == 0) & (~cv_preds_refuse)))

    rec_cov = round(float(np.median([p[0] for p in fold_params])), 3)
    rec_cos = round(float(np.median([p[1] for p in fold_params])), 3)
    full_metrics = _score_thresholds(signals, labels, np.arange(len(labels)), rec_cov, rec_cos)

    report = {
        "method": "5-fold StratifiedKFold grid search over (idf_coverage, max_tfidf_cosine)",
        "total_cases": int(len(labels)),
        "recommended_thresholds": {
            "refusal_min_idf_coverage": rec_cov,
            "refusal_min_tfidf_cosine": rec_cos,
        },
        "fold_thresholds": [{"min_idf_cov": p[0], "min_cos": p[1]} for p in fold_params],
        "cross_validated": {
            "answerable_recall": round(cv_tp / max(1, cv_tp + cv_fn), 4),
            "refusal_accuracy": round(cv_tn / max(1, cv_tn + cv_fp), 4),
            "balanced_accuracy": round(0.5 * (cv_tp / max(1, cv_tp + cv_fn) + cv_tn / max(1, cv_tn + cv_fp)), 4),
            "false_refusals": cv_fn,
            "missed_refusals": cv_fp,
            "brier_score": CalibrationEvaluator.brier_score(cv_probs.tolist(), labels.tolist()),
            "ece": CalibrationEvaluator.expected_calibration_error(cv_probs.tolist(), labels.tolist()),
        },
        "full_corpus_at_median_thresholds": {k: round(v, 4) if isinstance(v, float) else v for k, v in full_metrics.items()},
    }

    out_path = Path("data/eval/calibration_report.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    calibrate()
