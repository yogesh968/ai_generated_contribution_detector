from typing import Dict, List


def compute_feature_importance(feature_vector: Dict) -> List[Dict]:
    """
    Rank feature contributions to the AI likelihood score.
    Returns a sorted list of (feature_name, value, importance_weight).

    This is a lightweight proxy for SHAP-style importance when
    no trained model is available.
    """
    text = feature_vector.get("text_features", {})
    code = feature_vector.get("code_features", {})
    behavior = feature_vector.get("behavioral_features", {})

    # Define how strongly each feature correlates with AI generation
    feature_weights = {
        # Text
        "word_count": 0.7,
        "type_token_ratio": 0.8,
        "starts_capital": 0.5,
        "avg_sentence_length": 0.4,
        "punct_density": 0.3,

        # Code
        "has_docstring": 0.9,
        "comment_ratio": 0.85,
        "entropy": 0.6,
        "avg_line_length": 0.5,
        "complexity_ratio": 0.4,
        "func_count": 0.3,

        # Behavior
        "burst_ratio": 0.65,
        "night_commit_ratio": 0.55,
        "commit_frequency": 0.4,
    }

    all_features = {**text, **code, **behavior}
    importance_list = []

    for feature, value in all_features.items():
        weight = feature_weights.get(feature, 0.2)
        # Normalize value to 0-1 range heuristically
        normalized = min(float(value) / max(abs(float(value)) + 1, 1), 1.0)
        importance_list.append({
            "feature": feature,
            "value": value,
            "importance": round(weight * normalized, 4),
        })

    importance_list.sort(key=lambda x: x["importance"], reverse=True)
    return importance_list
