from typing import List, Dict
from backend.feature_extraction.embedding_generator import (
    generate_code_embedding,
    generate_text_embedding,
)
from backend.preprocessing.diff_parser import extract_added_code
from backend.preprocessing.text_cleaner import clean_commit_message
from backend.preprocessing.code_normalizer import normalize_code
from backend.constants import BASELINE_COMMIT_COUNT


def build_baseline(commits: List[Dict]) -> Dict:
    """
    Build contributor baseline profile from their earliest commits.
    Uses BASELINE_COMMIT_COUNT oldest commits.

    Returns:
        {
            "avg_code_embedding": [...],
            "avg_text_embedding": [...],
            "avg_line_count": float,
            "avg_comment_ratio": float,
            "commit_count": int
        }
    """
    baseline_commits = commits[-BASELINE_COMMIT_COUNT:]  # oldest first (list is newest-first)

    code_embeddings = []
    text_embeddings = []
    line_counts = []
    comment_ratios = []

    for commit in baseline_commits:
        msg = clean_commit_message(commit.get("message", ""))
        code = normalize_code(extract_added_code(commit.get("diff_files", [])))

        code_embeddings.append(generate_code_embedding(code))
        text_embeddings.append(generate_text_embedding(msg))

        lines = [l for l in code.split("\n") if l.strip()]
        line_counts.append(len(lines))

        comment_lines = sum(
            1 for l in lines
            if l.strip().startswith("#") or l.strip().startswith("//")
        )
        comment_ratios.append(comment_lines / max(len(lines), 1))

    def avg_vec(vecs):
        if not vecs:
            return []
        n = len(vecs[0])
        return [sum(v[i] for v in vecs) / len(vecs) for i in range(n)]

    return {
        "avg_code_embedding": avg_vec(code_embeddings),
        "avg_text_embedding": avg_vec(text_embeddings),
        "avg_line_count": sum(line_counts) / max(len(line_counts), 1),
        "avg_comment_ratio": sum(comment_ratios) / max(len(comment_ratios), 1),
        "commit_count": len(baseline_commits),
    }
