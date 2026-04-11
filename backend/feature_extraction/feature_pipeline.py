from typing import Dict, List

from backend.feature_extraction.text_features import compute_text_features
from backend.feature_extraction.code_features import compute_code_features
from backend.feature_extraction.behavioral_features import compute_behavioral_features
from backend.feature_extraction.embedding_generator import (
    generate_code_embedding,
    generate_text_embedding,
)
from backend.preprocessing.diff_parser import extract_added_code
from backend.preprocessing.text_cleaner import clean_commit_message
from backend.preprocessing.code_normalizer import normalize_code


def build_commit_feature_vector(commit: Dict, contributor_commits: List[Dict] = None) -> Dict:
    """
    Build a complete feature vector for a single commit.

    Args:
        commit: Enriched commit dict (sha, author, message, date, diff_files)
        contributor_commits: Full commit history for behavior analysis

    Returns:
        feature_vector: Dict with all extracted features
    """
    message = clean_commit_message(commit.get("message", ""))
    diff_files = commit.get("diff_files", [])
    added_code_raw = extract_added_code(diff_files)
    added_code_clean = normalize_code(added_code_raw)

    text_feats = compute_text_features(message)
    code_feats = compute_code_features(added_code_clean)
    behavior_feats = compute_behavioral_features(contributor_commits or [commit])

    text_embedding = generate_text_embedding(message)
    code_embedding = generate_code_embedding(added_code_clean)

    return {
        "sha": commit.get("sha"),
        "author": commit.get("author"),
        "date": commit.get("date"),

        # Flat features for ML model input
        "text_features": text_feats,
        "code_features": code_feats,
        "behavioral_features": behavior_feats,

        # Embeddings for similarity / drift
        "text_embedding": text_embedding,
        "code_embedding": code_embedding,

        # Metadata
        "total_diff_files": len(diff_files),
        "total_added_lines": sum(
            len(f.get("added_lines", [])) for f in diff_files
        ),
    }


def flatten_feature_vector(fv: Dict) -> List[float]:
    """
    Flatten a feature vector dict into a 1D numeric list for ML model inference.
    """
    values = []
    for section in ["text_features", "code_features", "behavioral_features"]:
        values.extend(fv.get(section, {}).values())

    values.append(fv.get("total_diff_files", 0))
    values.append(fv.get("total_added_lines", 0))
    return [float(v) for v in values]
