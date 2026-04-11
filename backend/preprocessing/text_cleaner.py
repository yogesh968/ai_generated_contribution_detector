import re


def clean_commit_message(message: str) -> str:
    """
    Normalize a commit message:
    - Strip leading/trailing whitespace
    - Remove excess newlines
    - Lowercase
    """
    message = message.strip()
    message = re.sub(r"\n+", " ", message)
    message = re.sub(r"\s{2,}", " ", message)
    return message.lower()


def clean_pr_body(body: str) -> str:
    """
    Clean pull request description text.
    Remove markdown artifacts, links, and HTML tags.
    """
    if not body:
        return ""
    body = re.sub(r"<[^>]+>", "", body)          # strip HTML
    body = re.sub(r"\[.*?\]\(.*?\)", "", body)    # strip markdown links
    body = re.sub(r"#+\s", "", body)              # strip headers
    body = re.sub(r"\s+", " ", body).strip()
    return body.lower()


def clean_code_comment(comment: str) -> str:
    """Strip comment markers and normalize whitespace."""
    comment = re.sub(r"^[#/*\s]+", "", comment, flags=re.MULTILINE)
    return comment.strip()
