"""String manipulation utility functions."""

import re
from typing import Dict, List

from src.utils._patterns import NON_LETTER_DIGIT
from src.utils._validation import extract_words


def reverse(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str, case_sensitive: bool = False) -> bool:
    """Check if a string is a palindrome.

    Args:
        s: The string to check.
        case_sensitive: If False (default), comparison ignores case.
    """
    cleaned = NON_LETTER_DIGIT.sub("", s)
    if not case_sensitive:
        cleaned = cleaned.lower()
    return cleaned == cleaned[::-1]


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, appending suffix if truncated."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length < len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def slugify(s: str) -> str:
    """Convert a string to a URL-friendly slug."""
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def word_count(s: str) -> Dict[str, int]:
    """Count the occurrences of each word in a string."""
    counts: Dict[str, int] = {}
    for word in extract_words(s):
        counts[word] = counts.get(word, 0) + 1
    return counts


def camel_to_snake(s: str) -> str:
    """Convert a camelCase or PascalCase string to snake_case."""
    result = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    result = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", result)
    return result.lower()


def snake_to_camel(s: str, pascal: bool = False) -> str:
    """Convert a snake_case string to camelCase or PascalCase."""
    parts = s.split("_")
    if pascal:
        return "".join(p.capitalize() for p in parts)
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def wrap_text(text: str, width: int) -> str:
    """Wrap text to the specified width, breaking on spaces."""
    if width <= 0:
        raise ValueError("Width must be positive")
    words = text.split()
    lines: List[str] = []
    current_line: List[str] = []
    current_length = 0
    for word in words:
        if current_length + len(word) + len(current_line) > width and current_line:
            lines.append(" ".join(current_line))
            current_line = [word]
            current_length = len(word)
        else:
            current_line.append(word)
            current_length += len(word)
    if current_line:
        lines.append(" ".join(current_line))
    return "\n".join(lines)


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    return sum(1 for c in s.lower() if c in "aeiou")


def mask_string(s: str, visible_chars: int = 4, mask_char: str = "*") -> str:
    """Mask a string, showing only the last visible_chars characters."""
    if visible_chars < 0:
        raise ValueError("visible_chars must be non-negative")
    if len(mask_char) != 1:
        raise ValueError("mask_char must be a single character")
    if len(s) <= visible_chars:
        return s
    return mask_char * (len(s) - visible_chars) + s[-visible_chars:]
