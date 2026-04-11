from typing import List, Dict
from collections import defaultdict


def group_commits_by_author(commits: List[Dict]) -> Dict[str, List[Dict]]:
    """
    Group a flat list of enriched commits by author name.

    Returns:
        {author_name: [commit, commit, ...]}
    """
    grouped = defaultdict(list)
    for commit in commits:
        author = commit.get("author", "unknown")
        grouped[author].append(commit)
    return dict(grouped)


def sort_commits_chronologically(commits: List[Dict]) -> List[Dict]:
    """Sort commits by date, oldest first."""
    return sorted(commits, key=lambda c: c.get("date", ""))


def filter_empty_diffs(commits: List[Dict]) -> List[Dict]:
    """Remove commits with no added code (merge commits, etc.)."""
    return [
        c for c in commits
        if any(len(f.get("added_lines", [])) > 0 for f in c.get("diff_files", []))
    ]
