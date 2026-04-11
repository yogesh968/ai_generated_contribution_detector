import re
from typing import Dict


def parse_github_url(url: str) -> Dict[str, str]:
    """
    Parse a GitHub URL into owner and repo name.

    Supports:
    - https://github.com/owner/repo
    - https://github.com/owner/repo.git
    - git@github.com:owner/repo.git

    Returns:
        {"owner": str, "repo": str}
    """
    # SSH format
    ssh_match = re.match(r"git@github\.com:([^/]+)/(.+?)(?:\.git)?$", url)
    if ssh_match:
        return {"owner": ssh_match.group(1), "repo": ssh_match.group(2)}

    # HTTPS format
    https_match = re.match(r"https?://github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$", url)
    if https_match:
        return {"owner": https_match.group(1), "repo": https_match.group(2)}

    # Fallback: last two path segments
    parts = url.rstrip("/").rstrip(".git").split("/")
    if len(parts) >= 2:
        return {"owner": parts[-2], "repo": parts[-1]}

    raise ValueError(f"Cannot parse GitHub URL: {url}")
