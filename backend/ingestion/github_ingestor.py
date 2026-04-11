from typing import List, Dict, Optional
from backend.services.github_service import GitHubService
from backend.services.git_service import GitService


def ingest_github_repo(repo_url: str, github_token: Optional[str] = None) -> Dict:
    """
    Ingest repository data from GitHub REST API.
    Returns enriched commit data with diffs.
    """
    service = GitHubService(github_token=github_token)
    return service.fetch_full_repository_data(repo_url)


def ingest_local_repo(repo_path: str, max_commits: int = 100) -> Dict:
    """
    Ingest repository data from a local Git repository.
    Uses GitPython (offline / privacy-preserving mode).
    """
    service = GitService(repo_path=repo_path)
    return service.fetch_full_repository_data(max_commits=max_commits)
