"""Shared validation helpers used across multiple utility modules."""

from typing import List


def require_non_empty(items: list, label: str) -> None:
    """Raise ValueError if *items* is empty."""
    if not items:
        raise ValueError(f"Cannot calculate {label} of empty list")


def require_int(value: object, name: str = "n") -> None:
    """Raise TypeError if *value* is not an int."""
    if not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")


def require_all_int(*values: object) -> None:
    """Raise TypeError unless every *value* is an int."""
    for v in values:
        if not isinstance(v, int):
            raise TypeError("Both arguments must be integers")


def extract_words(text: str) -> List[str]:
    """Lowercase *text* and return a list of cleaned word tokens.

    Splits on whitespace, strips non-word characters from each token,
    and drops empty results.
    """
    from src.utils._patterns import NON_ALNUM

    return [w for w in (NON_ALNUM.sub("", t) for t in text.lower().split()) if w]
