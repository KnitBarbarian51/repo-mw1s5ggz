"""Shared regex patterns used across multiple utility modules."""

import re

# Core email pattern (unanchored) for use in extraction/findall.
EMAIL_CORE = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Anchored email pattern for full-string validation.
EMAIL_ANCHORED = re.compile(rf"^{EMAIL_CORE}$")

# Compiled unanchored email pattern for extraction.
EMAIL_UNANCHORED = re.compile(EMAIL_CORE)

# Core URL pattern (anchored) for validation.
URL_ANCHORED = re.compile(
    r"^https?://"
    r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
    r"[a-zA-Z]{2,}"
    r"(?:/[^\s]*)?$"
)

# Unanchored URL pattern for extraction from text.
URL_UNANCHORED = re.compile(r"https?://[^\s<>\"']+|www\.[^\s<>\"']+")

# Non-alphanumeric character pattern (for stripping punctuation from words).
NON_ALNUM = re.compile(r"[^\w]")

# Non-letter/digit pattern (for cleaning palindrome checks).
NON_LETTER_DIGIT = re.compile(r"[^a-zA-Z0-9]")
