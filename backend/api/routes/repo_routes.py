from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from backend.ingestion.github_ingestor import ingest_github_repo
from backend.ingestion.commit_collector import (
    group_commits_by_author,
    sort_commits_chronologically,
    filter_empty_diffs,
)
from backend.models.inference_engine import run_inference
from backend.drift.drift_analyzer import analyze_contributor_drift
from backend.explainability.reason_generator import generate_explanation
from backend.config import GITHUB_TOKEN

router = APIRouter()


class AnalyzeRepoRequest(BaseModel):
    repo_url: str
    github_token: Optional[str] = None
    max_commits: Optional[int] = 50


@router.post("/analyze-repo")
def analyze_repo(request: AnalyzeRepoRequest):
    """
    Full repository analysis endpoint.
    Ingests commits → runs inference → computes drift → returns results.
    """
    try:
        token = request.github_token or GITHUB_TOKEN
        raw_data = ingest_github_repo(request.repo_url, github_token=token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ingestion failed: {str(e)}")

    commits = raw_data.get("commits", [])
    commits = filter_empty_diffs(commits)
    commits = sort_commits_chronologically(commits)
    by_author = group_commits_by_author(commits)

    results = {
        "repository": raw_data.get("repository"),
        "total_commits_analyzed": len(commits),
        "contributors": {}
    }

    for author, author_commits in by_author.items():
        inference_results = []
        for commit in author_commits[-request.max_commits:]:
            result = run_inference(commit, author_commits)
            explanation = generate_explanation(result)
            result["explanation"] = explanation
            inference_results.append(result)

        drift = analyze_contributor_drift(author_commits)

        results["contributors"][author] = {
            "commit_count": len(author_commits),
            "commits": inference_results,
            "drift_analysis": drift,
            "avg_ai_score": round(
                sum(r["final_score"] for r in inference_results) /
                max(len(inference_results), 1), 4
            )
        }

    return results
