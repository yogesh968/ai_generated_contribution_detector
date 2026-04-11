from typing import Dict, List, Tuple
from backend.drift.baseline_builder import build_baseline
from backend.drift.window_splitter import split_baseline_current
from backend.drift.drift_scorer import compute_drift_score
from backend.feature_extraction.embedding_generator import generate_code_embedding
from backend.preprocessing.diff_parser import extract_added_code
from backend.preprocessing.code_normalizer import normalize_code


def analyze_contributor_drift(commits: List[Dict]) -> Dict:
    """
    Full drift analysis for a contributor.

    Args:
        commits: All commits by the contributor (chronological order)

    Returns:
        {
            "baseline_commit_count": int,
            "current_window_size": int,
            "per_commit_drift": [...],
            "avg_drift_score": float,
            "max_drift_score": float,
            "drift_alerts": int,
        }
    """
    if len(commits) < 2:
        return {"error": "Insufficient commits for drift analysis"}

    baseline_commits, current_commits = split_baseline_current(commits)
    baseline = build_baseline(baseline_commits)

    per_commit_drift = []
    for commit in current_commits:
        code = normalize_code(extract_added_code(commit.get("diff_files", [])))
        embedding = generate_code_embedding(code)
        drift = compute_drift_score(baseline, embedding)

        per_commit_drift.append({
            "sha": commit.get("sha"),
            "date": commit.get("date"),
            "author": commit.get("author"),
            **drift
        })

    drift_scores = [d["drift_score"] for d in per_commit_drift]
    alerts = sum(1 for d in per_commit_drift if d["alert"])

    return {
        "baseline_commit_count": len(baseline_commits),
        "current_window_size": len(current_commits),
        "per_commit_drift": per_commit_drift,
        "avg_drift_score": round(sum(drift_scores) / max(len(drift_scores), 1), 4),
        "max_drift_score": round(max(drift_scores, default=0.0), 4),
        "drift_alerts": alerts,
    }
