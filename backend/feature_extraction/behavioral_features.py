from typing import List, Dict
from datetime import datetime


def compute_behavioral_features(commits: List[Dict]) -> Dict:
    """
    Compute contributor behavioral features across their commit history.

    Signals:
    - Commit frequency (commits/day)
    - Commit time-of-day patterns
    - Message length consistency
    - Burst patterns (many commits in short bursts)
    """
    if not commits:
        return _empty_behavioral_features()

    # ── Parse datetime ────────────────────────────────────────────────────────
    dates = []
    for c in commits:
        try:
            dt = datetime.fromisoformat(c.get("date", "").replace("Z", "+00:00"))
            dates.append(dt)
        except Exception:
            continue

    if not dates:
        return _empty_behavioral_features()

    dates.sort()

    # ── Commit frequency ──────────────────────────────────────────────────────
    span_days = max((dates[-1] - dates[0]).days, 1)
    commit_frequency = len(dates) / span_days

    # ── Hour distribution (detect unusual commit times) ───────────────────────
    hours = [d.hour for d in dates]
    avg_hour = sum(hours) / len(hours)
    night_commits = sum(1 for h in hours if h < 6 or h > 22)
    night_ratio = night_commits / len(hours)

    # ── Message length consistency ─────────────────────────────────────────────
    msg_lengths = [len(c.get("message", "")) for c in commits]
    avg_msg_len = sum(msg_lengths) / len(msg_lengths)
    msg_len_variance = sum((l - avg_msg_len) ** 2 for l in msg_lengths) / len(msg_lengths)

    # ── Burst detection: commits within 1-hour windows ────────────────────────
    burst_count = 0
    for i in range(1, len(dates)):
        delta_hours = (dates[i] - dates[i - 1]).total_seconds() / 3600
        if delta_hours < 1:
            burst_count += 1
    burst_ratio = burst_count / max(len(dates) - 1, 1)

    return {
        "commit_frequency": round(commit_frequency, 4),
        "avg_commit_hour": round(avg_hour, 2),
        "night_commit_ratio": round(night_ratio, 4),
        "avg_message_length": round(avg_msg_len, 2),
        "message_length_variance": round(msg_len_variance, 2),
        "burst_ratio": round(burst_ratio, 4),
        "total_commits_analyzed": len(commits),
    }


def _empty_behavioral_features() -> Dict:
    return {k: 0 for k in [
        "commit_frequency", "avg_commit_hour", "night_commit_ratio",
        "avg_message_length", "message_length_variance",
        "burst_ratio", "total_commits_analyzed"
    ]}
