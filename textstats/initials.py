"""Initials of a name."""


def initials(name: str) -> str:
    """Uppercased first letters of each whitespace-separated word in ``name``."""
    return "".join(word[0].upper() for word in name.split())
