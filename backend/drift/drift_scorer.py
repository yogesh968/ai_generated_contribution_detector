from typing import Dict
from backend.drift.similarity_metrics import cosine_similarity, kl_divergence
from backend.constants import DRIFT_ALERT_THRESHOLD


def compute_drift_score(baseline: Dict, current_embedding: list) -> Dict:
    """
    Compute the drift score between baseline profile and a current commit.

    Args:
        baseline: Output from baseline_builder.build_baseline()
        current_embedding: Code embedding vector of the current commit

    Returns:
        {
            "code_similarity": float,    # 1.0 = identical style
            "drift_score": float,        # 0.0 = no drift, 1.0 = max drift
            "alert": bool,               # True if drift exceeds threshold
            "kl_divergence": float,
        }
    """
    baseline_emb = baseline.get("avg_code_embedding", [])

    if not baseline_emb or not current_embedding:
        return _no_drift_result()

    code_sim = cosine_similarity(baseline_emb, current_embedding)
    kl_div = kl_divergence(baseline_emb, current_embedding)

    # Drift is inverse of similarity, scaled 0→1
    drift_score = round(1.0 - max(code_sim, 0.0), 4)

    return {
        "code_similarity": code_sim,
        "drift_score": drift_score,
        "alert": drift_score > DRIFT_ALERT_THRESHOLD,
        "kl_divergence": kl_div,
    }


def _no_drift_result() -> Dict:
    return {
        "code_similarity": 1.0,
        "drift_score": 0.0,
        "alert": False,
        "kl_divergence": 0.0,
    }
