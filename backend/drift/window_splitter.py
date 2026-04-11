from typing import List, Dict, Tuple
from backend.constants import BASELINE_COMMIT_COUNT, DRIFT_WINDOW_SIZE


def split_baseline_current(commits: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
    """
    Split commit history into baseline (old) and current (recent) windows.

    Commits list should be chronological (oldest → newest).
    - Baseline: first BASELINE_COMMIT_COUNT commits
    - Current:  last DRIFT_WINDOW_SIZE commits

    Returns:
        (baseline_commits, current_commits)
    """
    if len(commits) < BASELINE_COMMIT_COUNT + DRIFT_WINDOW_SIZE:
        # Not enough data — use halves
        mid = max(len(commits) // 2, 1)
        return commits[:mid], commits[mid:]

    baseline = commits[:BASELINE_COMMIT_COUNT]
    current = commits[-DRIFT_WINDOW_SIZE:]
    return baseline, current
