import re


def normalize_code(code: str) -> str:
    """
    Normalize source code before feature extraction:
    - Strip comments
    - Normalize whitespace
    - Lowercase identifiers
    - Remove blank lines
    """
    # Remove single-line comments (Python/JS/Java style)
    code = re.sub(r"#.*", "", code)
    code = re.sub(r"//.*", "", code)

    # Remove multi-line comments
    code = re.sub(r"/\*.*?\*/", "", code, flags=re.DOTALL)
    code = re.sub(r'""".*?"""', "", code, flags=re.DOTALL)
    code = re.sub(r"'''.*?'''", "", code, flags=re.DOTALL)

    # Normalize whitespace
    lines = [line.strip() for line in code.split("\n")]
    lines = [line for line in lines if line]  # remove blanks

    return "\n".join(lines)


def remove_string_literals(code: str) -> str:
    """Replace string literals with a placeholder to reduce noise."""
    code = re.sub(r'"[^"]*"', '"__STR__"', code)
    code = re.sub(r"'[^']*'", "'__STR__'", code)
    return code


def extract_identifiers(code: str) -> list:
    """Extract all identifier tokens from code."""
    return re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code)
