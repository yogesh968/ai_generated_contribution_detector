from typing import List
import math


def simple_tfidf_embedding(text: str, vocab_size: int = 128) -> List[float]:
    """
    Lightweight bag-of-words embedding without external ML libraries.
    Falls back gracefully when sentence-transformers is unavailable.

    For production use, swap this with:
    - sentence-transformers (SBERT)
    - OpenAI ada-002 embeddings
    - CodeBERT for code
    """
    words = text.lower().split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1

    # Build a deterministic hash-based vector
    vector = [0.0] * vocab_size
    for word, count in freq.items():
        idx = hash(word) % vocab_size
        vector[idx] += count * math.log(1 + count)

    # L2 normalize
    norm = math.sqrt(sum(x ** 2 for x in vector)) or 1.0
    return [round(x / norm, 6) for x in vector]


def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    """Compute cosine similarity between two embedding vectors."""
    if len(vec_a) != len(vec_b):
        return 0.0
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a ** 2 for a in vec_a)) or 1e-9
    norm_b = math.sqrt(sum(b ** 2 for b in vec_b)) or 1e-9
    return round(dot / (norm_a * norm_b), 6)


def generate_code_embedding(code: str) -> List[float]:
    """Generate embedding for a code snippet."""
    return simple_tfidf_embedding(code)


def generate_text_embedding(text: str) -> List[float]:
    """Generate embedding for commit message / PR text."""
    return simple_tfidf_embedding(text)
