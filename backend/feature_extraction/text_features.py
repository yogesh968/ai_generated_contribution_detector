import math
import re
from typing import Dict


def compute_text_features(text: str) -> Dict:
    """
    Extract NLP-based features from commit messages or PR text.
    Returns a feature dictionary.
    """
    if not text or not text.strip():
        return _empty_text_features()

    words = text.split()
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]

    char_count = len(text)
    word_count = len(words)
    sentence_count = max(len(sentences), 1)

    avg_word_length = sum(len(w) for w in words) / max(word_count, 1)
    avg_sentence_length = word_count / sentence_count

    # Type-Token Ratio: lexical diversity
    unique_words = set(w.lower() for w in words)
    ttr = len(unique_words) / max(word_count, 1)

    # Punctuation density
    punct_count = len(re.findall(r'[.,;:!?()"\'-]', text))
    punct_density = punct_count / max(char_count, 1)

    # Uppercase ratio (AI text tends to be well-formatted)
    upper_count = sum(1 for c in text if c.isupper())
    upper_ratio = upper_count / max(char_count, 1)

    # Does it start with a capital? (AI tends to always)
    starts_capital = int(text[0].isupper()) if text else 0

    return {
        "char_count": char_count,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "avg_word_length": round(avg_word_length, 4),
        "avg_sentence_length": round(avg_sentence_length, 4),
        "type_token_ratio": round(ttr, 4),
        "punct_density": round(punct_density, 4),
        "upper_ratio": round(upper_ratio, 4),
        "starts_capital": starts_capital,
    }


def _empty_text_features() -> Dict:
    return {k: 0 for k in [
        "char_count", "word_count", "sentence_count",
        "avg_word_length", "avg_sentence_length",
        "type_token_ratio", "punct_density", "upper_ratio", "starts_capital"
    ]}
