import math
import re
from collections import Counter
from typing import Dict


def compute_code_features(code: str) -> Dict:
    """
    Extract structural and statistical features from source code.
    These are strong signals for AI-generated code detection.
    """
    if not code or not code.strip():
        return _empty_code_features()

    lines = [l for l in code.split("\n") if l.strip()]
    line_count = max(len(lines), 1)

    # ── Entropy (Shannon) ────────────────────────────────────────────────────
    chars = list(code)
    freq = Counter(chars)
    total = len(chars)
    entropy = -sum(
        (c / total) * math.log2(c / total)
        for c in freq.values() if c > 0
    )

    # ── Line length stats ─────────────────────────────────────────────────────
    lengths = [len(l) for l in lines]
    avg_line_length = sum(lengths) / line_count
    max_line_length = max(lengths)

    # ── Comment ratio ─────────────────────────────────────────────────────────
    comment_lines = sum(
        1 for l in lines
        if l.strip().startswith("#") or l.strip().startswith("//")
        or l.strip().startswith("*")
    )
    comment_ratio = comment_lines / line_count

    # ── Identifier naming: snake_case vs camelCase ratio ─────────────────────
    identifiers = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code)
    snake = sum(1 for i in identifiers if "_" in i and i == i.lower())
    camel = sum(1 for i in identifiers if re.search(r'[a-z][A-Z]', i))
    total_ids = max(len(identifiers), 1)
    snake_ratio = snake / total_ids
    camel_ratio = camel / total_ids

    # ── Cyclomatic complexity proxy ───────────────────────────────────────────
    keywords = ["if ", "elif ", "else:", "for ", "while ", "try:", "except", "case "]
    complexity = sum(
        sum(1 for kw in keywords if kw in line)
        for line in lines
    )
    complexity_ratio = complexity / line_count

    # ── Docstring presence ───────────────────────────────────────────────────
    has_docstring = int('"""' in code or "'''" in code)

    # ── Function/class definition density ────────────────────────────────────
    func_count = len(re.findall(r'\bdef\s+\w+', code))
    class_count = len(re.findall(r'\bclass\s+\w+', code))

    return {
        "line_count": line_count,
        "entropy": round(entropy, 4),
        "avg_line_length": round(avg_line_length, 4),
        "max_line_length": max_line_length,
        "comment_ratio": round(comment_ratio, 4),
        "snake_case_ratio": round(snake_ratio, 4),
        "camel_case_ratio": round(camel_ratio, 4),
        "complexity_ratio": round(complexity_ratio, 4),
        "has_docstring": has_docstring,
        "func_count": func_count,
        "class_count": class_count,
    }


def _empty_code_features() -> Dict:
    return {k: 0 for k in [
        "line_count", "entropy", "avg_line_length", "max_line_length",
        "comment_ratio", "snake_case_ratio", "camel_case_ratio",
        "complexity_ratio", "has_docstring", "func_count", "class_count"
    ]}
