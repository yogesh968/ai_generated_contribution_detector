from typing import List, Optional
from backend.models.model_loader import ModelRegistry
from backend.feature_extraction.feature_pipeline import flatten_feature_vector

# Paths to saved model files
TEXT_MODEL_PATH = "ml/saved_models/text_classifier.pkl"
CODE_MODEL_PATH = "ml/saved_models/code_classifier.pkl"


def predict_ai_probability(feature_vector: dict) -> float:
    """
    Run ML model inference on a feature vector.
    Falls back to returning -1.0 if no trained model is available.

    Returns:
        float: Probability [0.0 - 1.0] that the commit is AI-generated.
               Returns -1.0 if models are not yet trained.
    """
    flat_vec = flatten_feature_vector(feature_vector)

    text_model = ModelRegistry.get("text_classifier", TEXT_MODEL_PATH)
    code_model = ModelRegistry.get("code_classifier", CODE_MODEL_PATH)

    probabilities = []

    if text_model is not None:
        try:
            prob = text_model.predict_proba([flat_vec])[0][1]
            probabilities.append(prob)
        except Exception:
            pass

    if code_model is not None:
        try:
            prob = code_model.predict_proba([flat_vec])[0][1]
            probabilities.append(prob)
        except Exception:
            pass

    if not probabilities:
        return -1.0  # signal: no model available

    return round(sum(probabilities) / len(probabilities), 4)
