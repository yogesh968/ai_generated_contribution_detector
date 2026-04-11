from typing import Dict
from backend.feature_extraction.feature_pipeline import build_commit_feature_vector
from backend.models.ai_classifier import predict_ai_probability
from backend.models.heuristic_scorer import heuristic_score
from backend.scoring.score_aggregator import aggregate_scores


def run_inference(commit: Dict, contributor_commits: list = None) -> Dict:
    """
    End-to-end prediction for a single commit.

    1. Build feature vector
    2. Run ML classifier (if available)
    3. Run heuristic scorer
    4. Aggregate into final score

    Returns:
        result: {
            sha, author, date,
            ml_score, heuristic_score, final_score, risk_label,
            feature_vector
        }
    """
    feature_vector = build_commit_feature_vector(commit, contributor_commits)

    ml_prob = predict_ai_probability(feature_vector)
    h_score = heuristic_score(feature_vector)

    final_score, risk = aggregate_scores(
        ml_score=ml_prob,
        heuristic=h_score,
        drift_score=0.0  # drift is computed separately
    )

    return {
        "sha": commit.get("sha"),
        "author": commit.get("author"),
        "date": commit.get("date"),
        "ml_score": ml_prob,
        "heuristic_score": h_score,
        "final_score": final_score,
        "risk_label": risk,
        "feature_vector": feature_vector,
    }
