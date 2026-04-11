from git import Repo
from typing import List, Dict, Optional


class GitService:
    """
    Local Git repository service using GitPython.
    Used for:
    - Local repo ingestion
    - Offline analysis
    - Privacy-preserving mode
    """

    def __init__(self, repo_path: str):
        self.repo = Repo(repo_path)

        if self.repo.bare:
            raise ValueError("Invalid repository path or empty repo")

    def get_commits(self, max_count: Optional[int] = None) -> List[Dict]:
        """
        Fetch commit history from local repository.
        """
        commits_data = []
        commits = list(self.repo.iter_commits(max_count=max_count))

        for commit in commits:
            commits_data.append({
                "sha": commit.hexsha,
                "author": commit.author.name,
                "email": commit.author.email,
                "message": commit.message.strip(),
                "date": commit.committed_datetime.isoformat()
            })

        return commits_data

    def get_commit_diff(self, commit_sha: str) -> List[Dict]:
        """
        Extract diff and added lines for a specific commit.
        Core input for AI code detection.
        """
        commit = self.repo.commit(commit_sha)
        parent = commit.parents[0] if commit.parents else None

        diff_files_data = []

        if parent:
            diffs = parent.diff(commit, create_patch=True)

            for diff in diffs:
                patch = diff.diff.decode("utf-8", errors="ignore")
                added_lines = []

                for line in patch.split("\n"):
                    if line.startswith("+") and not line.startswith("+++"):
                        added_lines.append(line[1:].strip())

                diff_files_data.append({
                    "filename": diff.b_path,
                    "change_type": diff.change_type,
                    "added_lines": added_lines,
                    "raw_patch": patch
                })

        return diff_files_data

    def fetch_full_repository_data(self, max_commits: int = 100) -> Dict:
        """
        Complete local ingestion pipeline:
        Commits + Diffs + Metadata
        """
        commits = self.get_commits(max_count=max_commits)
        enriched_commits = []

        for commit in commits:
            sha = commit["sha"]
            diff_data = self.get_commit_diff(sha)

            enriched_commits.append({
                **commit,
                "diff_files": diff_data
            })

        return {
            "repository": {
                "path": self.repo.working_dir,
                "branch": self.repo.active_branch.name
            },
            "commits": enriched_commits,
            "total_commits": len(enriched_commits)
        }