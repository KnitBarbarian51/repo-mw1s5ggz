"""Text processing and analysis utilities."""

import re
from collections import Counter
from typing import Dict, List, Tuple

from src.utils._patterns import EMAIL_UNANCHORED, URL_UNANCHORED
from src.utils._validation import extract_words


def extract_emails(text: str) -> List[str]:
    """Extract all email addresses from text."""
    return EMAIL_UNANCHORED.findall(text)


def extract_urls(text: str) -> List[str]:
    """Extract all URLs from text."""
    return URL_UNANCHORED.findall(text)


def extract_numbers(text: str) -> List[float]:
    """Extract all numbers (int and float) from text."""
    pattern = r"-?\d+\.?\d*"
    return [float(n) for n in re.findall(pattern, text)]


def remove_html_tags(html: str) -> str:
    """Remove HTML tags and comments from a string.

    Handles well-formed tags, self-closing tags, HTML comments, and
    unclosed tags at the end of the input.  This is a best-effort
    utility for plain-text extraction — it is **not** a security
    control.  Do not rely on it for XSS prevention; use a dedicated
    sanitisation library (e.g. ``bleach``) instead.
    """
    text = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"<[^>]*$", "", text, flags=re.MULTILINE)
    return text


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace: collapse multiple spaces, strip leading/trailing."""
    return re.sub(r"\s+", " ", text).strip()


def char_frequency(text: str, case_sensitive: bool = False) -> Dict[str, int]:
    """Calculate character frequency in text."""
    if not case_sensitive:
        text = text.lower()
    return dict(Counter(c for c in text if not c.isspace()))


def ngrams(text: str, n: int) -> List[Tuple[str, ...]]:
    """Generate n-grams from the words in a text."""
    if n < 1:
        raise ValueError("n must be at least 1")
    words = text.split()
    if len(words) < n:
        return []
    return [tuple(words[i : i + n]) for i in range(len(words) - n + 1)]


def levenshtein_distance(s1: str, s2: str) -> int:
    """Calculate the Levenshtein (edit) distance between two strings."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    prev_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        curr_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = prev_row[j + 1] + 1
            deletions = curr_row[j] + 1
            substitutions = prev_row[j] + (c1 != c2)
            curr_row.append(min(insertions, deletions, substitutions))
        prev_row = curr_row
    return prev_row[-1]


def caesar_cipher(text: str, shift: int, decrypt: bool = False) -> str:
    """Apply Caesar cipher encryption/decryption to text.

    .. warning::
        This is an educational/toy cipher with no cryptographic
        strength.  Never use it to protect real data — use the
        :mod:`cryptography` library or similar for actual encryption.
    """
    if decrypt:
        shift = -shift
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def sentence_tokenize(text: str) -> List[str]:
    """Split text into sentences."""
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s for s in sentences if s]


def find_repeated_words(text: str) -> List[str]:
    """Find words that appear more than once in text."""
    counts = Counter(extract_words(text))
    return sorted(word for word, count in counts.items() if count > 1)


def text_similarity(text1: str, text2: str) -> float:
    """Calculate a simple word-overlap similarity between two texts (Jaccard index)."""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    if not words1 and not words2:
        return 1.0
    if not words1 or not words2:
        return 0.0
    intersection = words1 & words2
    union = words1 | words2
    return len(intersection) / len(union)
