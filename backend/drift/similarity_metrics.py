import math
from typing import List


def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    """Cosine similarity between two vectors."""
    if not vec_a or not vec_b or len(vec_a) != len(vec_b):
        return 0.0
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a ** 2 for a in vec_a)) or 1e-9
    norm_b = math.sqrt(sum(b ** 2 for b in vec_b)) or 1e-9
    return round(dot / (norm_a * norm_b), 6)


def kl_divergence(p: List[float], q: List[float], epsilon: float = 1e-9) -> float:
    """
    KL Divergence D_KL(P || Q).
    Measures how much distribution P diverges from Q.
    Higher = more drift.
    """
    if len(p) != len(q):
        return 0.0

    # Normalize to distributions
    sum_p = sum(p) or 1.0
    sum_q = sum(q) or 1.0
    p = [x / sum_p + epsilon for x in p]
    q = [x / sum_q + epsilon for x in q]

    return round(sum(pi * math.log(pi / qi) for pi, qi in zip(p, q)), 6)


def euclidean_distance(vec_a: List[float], vec_b: List[float]) -> float:
    """Euclidean distance between two vectors."""
    if len(vec_a) != len(vec_b):
        return 0.0
    return round(math.sqrt(sum((a - b) ** 2 for a, b in zip(vec_a, vec_b))), 6)
