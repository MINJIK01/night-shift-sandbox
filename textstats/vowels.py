"""Vowel counting helper."""

_VOWELS = frozenset("aeiou")


def count_vowels(text: str) -> int:
    """Number of English vowels (a, e, i, o, u) in ``text``, ignoring case."""
    return sum(1 for char in text.lower() if char in _VOWELS)
