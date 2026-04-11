import requests
from typing import Dict, List, Optional


class GitHubService:
    """
    GitHub API client for fetching repository data:
    - Commits
    - Commit diffs
    - Pull Requests
    - Comments
    """

    def __init__(self, github_token: Optional[str] = None):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Accept": "application/vnd.github+json"
        }

        if github_token:
            self.headers["Authorization"] = f"Bearer {github_token}"

    def _request(self, endpoint: str, params: Dict = None) -> Dict:
        """Internal helper to call GitHub API safely."""
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)

        if response.status_code != 200:
            raise Exception(
                f"GitHub API Error {response.status_code}: {response.text}"
            )

        return response.json()

    def parse_repo_url(self, repo_url: str) -> Dict[str, str]:
        """
        Extract owner and repo name from URL.
        Example:
        https://github.com/user/repo -> {owner: user, repo: repo}
        """
        parts = repo_url.rstrip("/").split("/")
        if len(parts) < 2:
            raise ValueError("Invalid GitHub URL")

        return {
            "owner": parts[-2],
            "repo": parts[-1]
        }

    def get_repository_metadata(self, owner: str, repo: str) -> Dict:
        """Fetch repository metadata."""
        return self._request(f"/repos/{owner}/{repo}")

    def get_commits(self, owner: str, repo: str, per_page: int = 100) -> List[Dict]:
        """Fetch commit list."""
        params = {"per_page": per_page}
        return self._request(f"/repos/{owner}/{repo}/commits", params=params)

    def get_commit_details(self, owner: str, repo: str, sha: str) -> Dict:
        """Fetch detailed commit data including file diffs."""
        return self._request(f"/repos/{owner}/{repo}/commits/{sha}")

    def get_pull_requests(self, owner: str, repo: str, state: str = "all") -> List[Dict]:
        """Fetch pull requests."""
        params = {"state": state, "per_page": 100}
        return self._request(f"/repos/{owner}/{repo}/pulls", params=params)

    def get_issue_comments(self, owner: str, repo: str, issue_number: int) -> List[Dict]:
        """Fetch PR/issue comments."""
        return self._request(
            f"/repos/{owner}/{repo}/issues/{issue_number}/comments"
        )

    def extract_diff_data(self, commit_details: Dict) -> List[Dict]:
        """
        Extract file-level diff information and added lines only.
        Critical for AI code detection (analyzing generated code).
        """
        files = commit_details.get("files", [])
        diff_files = []

        for file in files:
            patch = file.get("patch", "")
            added_lines = []

            if patch:
                for line in patch.split("\n"):
                    # Only capture newly added code
                    if line.startswith("+") and not line.startswith("+++"):
                        added_lines.append(line[1:].strip())

            diff_files.append({
                "filename": file.get("filename"),
                "status": file.get("status"),
                "additions": file.get("additions"),
                "deletions": file.get("deletions"),
                "changes": file.get("changes"),
                "added_lines": added_lines,
                "raw_patch": patch
            })

        return diff_files

    def fetch_full_repository_data(self, repo_url: str) -> Dict:
        """
        End-to-end ingestion:
        Repo -> Commits -> Diffs -> PRs -> Comments
        """
        repo_info = self.parse_repo_url(repo_url)
        owner, repo = repo_info["owner"], repo_info["repo"]

        metadata = self.get_repository_metadata(owner, repo)
        commits = self.get_commits(owner, repo)
        pull_requests = self.get_pull_requests(owner, repo)

        enriched_commits = []

        for commit in commits:
            sha = commit["sha"]
            details = self.get_commit_details(owner, repo, sha)
            diff_data = self.extract_diff_data(details)

            enriched_commits.append({
                "sha": sha,
                "author": commit["commit"]["author"]["name"],
                "message": commit["commit"]["message"],
                "date": commit["commit"]["author"]["date"],
                "diff_files": diff_data
            })

        return {
            "repository": {
                "name": metadata.get("name"),
                "full_name": metadata.get("full_name"),
                "description": metadata.get("description"),
                "stars": metadata.get("stargazers_count"),
                "forks": metadata.get("forks_count")
            },
            "commits": enriched_commits,
            "pull_requests": pull_requests,
            "total_commits": len(enriched_commits),
            "total_prs": len(pull_requests)
        }