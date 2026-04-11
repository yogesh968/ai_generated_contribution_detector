import re
from typing import List, Dict


def parse_unified_diff(patch: str) -> Dict:
    """
    Parse a unified diff patch string.
    Returns added lines, removed lines, and hunk headers.
    """
    added_lines = []
    removed_lines = []
    hunk_headers = []

    for line in patch.split("\n"):
        if line.startswith("@@"):
            hunk_headers.append(line)
        elif line.startswith("+") and not line.startswith("+++"):
            added_lines.append(line[1:])
        elif line.startswith("-") and not line.startswith("---"):
            removed_lines.append(line[1:])

    return {
        "added_lines": added_lines,
        "removed_lines": removed_lines,
        "hunk_headers": hunk_headers,
        "net_additions": len(added_lines) - len(removed_lines)
    }


def extract_added_code(diff_files: List[Dict]) -> str:
    """
    Flatten all added lines across multiple diff files into one string.
    Used as input for code feature extraction.
    """
    all_added = []
    for file in diff_files:
        all_added.extend(file.get("added_lines", []))
    return "\n".join(all_added)


def filter_code_files(diff_files: List[Dict], extensions: set) -> List[Dict]:
    """
    Filter diff files to only include supported code file types.
    """
    return [
        f for f in diff_files
        if any(f.get("filename", "").endswith(ext) for ext in extensions)
    ]
