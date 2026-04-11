from typing import Tuple
from backend.constants import (
    WEIGHT_TEXT_MODEL, WEIGHT_CODE_MODEL,
    WEIGHT_DRIFT_SCORE, WEIGHT_HEURISTIC,
    LOW_RISK_THRESHOLD, MEDIUM_RISK_THRESHOLD, HIGH_RISK_THRESHOLD
)


def aggregate_scores(
    ml_score: float,
    heuristic: float,
    drift_score: float = 0.0
) -> Tuple[float, str]:
    """
    Combine ML model score, heuristic score, and drift score into a
    single final AI likelihood score.

    If ML model is unavailable (ml_score == -1.0), fall back to
    heuristic + drift only with re-weighted combination.

    Returns:
        (final_score, risk_label)
    """
    if ml_score < 0:
        # No trained model — use heuristic + drift
        final = (heuristic * 0.7) + (drift_score * 0.3)
    else:
        final = (
            ml_score * (WEIGHT_TEXT_MODEL + WEIGHT_CODE_MODEL) +
            heuristic * WEIGHT_HEURISTIC +
            drift_score * WEIGHT_DRIFT_SCORE
        )

    final = round(min(max(final, 0.0), 1.0), 4)

    if final >= HIGH_RISK_THRESHOLD:
        label = "HIGH"
    elif final >= MEDIUM_RISK_THRESHOLD:
        label = "MEDIUM"
    elif final >= LOW_RISK_THRESHOLD:
        label = "LOW"
    else:
        label = "MINIMAL"

    return final, label
