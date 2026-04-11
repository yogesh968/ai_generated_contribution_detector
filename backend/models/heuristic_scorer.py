from typing import Dict
from backend.constants import (
    LOW_RISK_THRESHOLD, MEDIUM_RISK_THRESHOLD, HIGH_RISK_THRESHOLD
)


def heuristic_score(feature_vector: Dict) -> float:
    """
    Rule-based AI likelihood scorer.
    Returns a score between 0.0 (human) and 1.0 (AI).

    Heuristics based on known AI code/text patterns:
    - Very high comment ratio
    - Perfect naming conventions
    - Very consistent message length
    - High docstring presence
    - Suspiciously clean code entropy
    """
    score = 0.0
    weight_sum = 0.0

    text = feature_vector.get("text_features", {})
    code = feature_vector.get("code_features", {})
    behavior = feature_vector.get("behavioral_features", {})

    # ── Text signals ─────────────────────────────────────────────────────────
    # AI tends to write longer, more polished commit messages
    if text.get("word_count", 0) > 30:
        score += 0.6; weight_sum += 1
    else:
        score += 0.1; weight_sum += 1

    # AI messages almost always start with capital letter
    if text.get("starts_capital", 0):
        score += 0.4; weight_sum += 1
    else:
        score += 0.1; weight_sum += 1

    # Very high type-token ratio = diverse vocabulary = AI
    if text.get("type_token_ratio", 0) > 0.85:
        score += 0.7; weight_sum += 1
    else:
        score += 0.2; weight_sum += 1

    # ── Code signals ─────────────────────────────────────────────────────────
    # AI almost always adds docstrings
    if code.get("has_docstring", 0):
        score += 0.8; weight_sum += 1
    else:
        score += 0.1; weight_sum += 1

    # Very high comment ratio is a strong AI signal
    if code.get("comment_ratio", 0) > 0.3:
        score += 0.75; weight_sum += 1
    else:
        score += 0.15; weight_sum += 1

    # AI code tends to be very consistent in line lengths
    avg_len = code.get("avg_line_length", 0)
    if 40 <= avg_len <= 80:
        score += 0.5; weight_sum += 1
    else:
        score += 0.2; weight_sum += 1

    # ── Behavioral signals ───────────────────────────────────────────────────
    # Burst commits (many in short time) can indicate AI-assisted sessions
    if behavior.get("burst_ratio", 0) > 0.5:
        score += 0.6; weight_sum += 1
    else:
        score += 0.1; weight_sum += 1

    return round(score / max(weight_sum, 1), 4)


def risk_label(score: float) -> str:
    if score >= HIGH_RISK_THRESHOLD:
        return "HIGH"
    elif score >= MEDIUM_RISK_THRESHOLD:
        return "MEDIUM"
    elif score >= LOW_RISK_THRESHOLD:
        return "LOW"
    return "MINIMAL"
