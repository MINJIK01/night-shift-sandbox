import re


def longest_line(text: str) -> int:
    """Number of characters in the longest line of ``text``.

    Line break characters (``\\n``, ``\\r\\n``, ``\\r``) are not counted.
    Returns 0 for an empty string.
    """
    return max(len(line) for line in re.split(r"\r\n|\n|\r", text))
