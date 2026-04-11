from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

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


class ContributorRequest(BaseModel):
    repo_url: str
    contributor_name: str
    github_token: Optional[str] = None


@router.post("/contributor-profile")
def get_contributor_profile(request: ContributorRequest):
    """
    Get full AI analysis profile for a specific contributor.
    """
    try:
        token = request.github_token or GITHUB_TOKEN
        raw_data = ingest_github_repo(request.repo_url, github_token=token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    commits = filter_empty_diffs(raw_data.get("commits", []))
    commits = sort_commits_chronologically(commits)
    by_author = group_commits_by_author(commits)

    author_commits = by_author.get(request.contributor_name)
    if not author_commits:
        raise HTTPException(
            status_code=404,
            detail=f"Contributor '{request.contributor_name}' not found in repo."
        )

    inference_results = []
    for commit in author_commits:
        result = run_inference(commit, author_commits)
        result["explanation"] = generate_explanation(result)
        inference_results.append(result)

    drift = analyze_contributor_drift(author_commits)

    return {
        "contributor": request.contributor_name,
        "commit_count": len(author_commits),
        "avg_ai_score": round(
            sum(r["final_score"] for r in inference_results) / max(len(inference_results), 1), 4
        ),
        "commits": inference_results,
        "drift_analysis": drift,
    }


@router.get("/contributors")
def list_contributors(repo_url: str, github_token: Optional[str] = None):
    """List all contributors in a repository with their commit counts."""
    try:
        token = github_token or GITHUB_TOKEN
        raw_data = ingest_github_repo(repo_url, github_token=token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    commits = raw_data.get("commits", [])
    by_author = group_commits_by_author(commits)

    return {
        "repository": raw_data.get("repository", {}).get("full_name"),
        "contributors": [
            {"name": author, "commit_count": len(c)}
            for author, c in by_author.items()
        ]
    }
