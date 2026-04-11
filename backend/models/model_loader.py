import os
import pickle
from typing import Optional


def load_model(model_path: str):
    """
    Load a serialized ML model from disk (.pkl).
    Returns None if model file does not exist.
    """
    if not os.path.exists(model_path):
        return None
    with open(model_path, "rb") as f:
        return pickle.load(f)


def save_model(model, model_path: str) -> None:
    """Serialize and save a trained model."""
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    with open(model_path, "wb") as f:
        pickle.dump(model, f)


class ModelRegistry:
    """
    Centralized model loader with lazy loading and caching.
    """

    _cache = {}

    @classmethod
    def get(cls, name: str, path: str) -> Optional[object]:
        if name not in cls._cache:
            model = load_model(path)
            cls._cache[name] = model
        return cls._cache[name]

    @classmethod
    def clear(cls):
        cls._cache.clear()
