"""Input validation utility functions."""

import re
from typing import Optional


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    pattern = (
        r"^https?://"
        r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
        r"[a-zA-Z]{2,}"
        r"(?:/[^\s]*)?$"
    )
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_valid_phone(phone: str, country_code: str = "US") -> bool:
    """Validate a phone number format.

    Args:
        phone: The phone number string to validate.
        country_code: Country code for format validation (default: US).
    """
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    if country_code == "US":
        return bool(re.match(r"^(\+1)?[2-9]\d{9}$", cleaned))
    elif country_code == "UK":
        return bool(re.match(r"^(\+44)?[1-9]\d{9,10}$", cleaned))
    return len(cleaned) >= 7 and cleaned.lstrip("+").isdigit()


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    cleaned = number.replace(" ", "").replace("-", "")
    if not cleaned.isdigit() or len(cleaned) < 13 or len(cleaned) > 19:
        return False
    digits = [int(d) for d in cleaned]
    digits.reverse()
    total = 0
    for i, d in enumerate(digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def is_strong_password(
    password: str,
    min_length: int = 8,
    require_upper: bool = True,
    require_lower: bool = True,
    require_digit: bool = True,
    require_special: bool = True,
) -> bool:
    """Check if a password meets strength requirements."""
    if len(password) < min_length:
        return False
    if require_upper and not any(c.isupper() for c in password):
        return False
    if require_lower and not any(c.islower() for c in password):
        return False
    if require_digit and not any(c.isdigit() for c in password):
        return False
    if require_special and not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        return False
    return True


def validate_range(
    value: float,
    min_val: Optional[float] = None,
    max_val: Optional[float] = None,
    inclusive: bool = True,
) -> bool:
    """Validate that a value falls within a given range."""
    if min_val is not None:
        if inclusive and value < min_val:
            return False
        if not inclusive and value <= min_val:
            return False
    if max_val is not None:
        if inclusive and value > max_val:
            return False
        if not inclusive and value >= max_val:
            return False
    return True


def is_valid_hex_color(color: str) -> bool:
    """Validate a hex color code (with or without # prefix)."""
    if color.startswith("#"):
        color = color[1:]
    if len(color) not in (3, 6):
        return False
    return bool(re.match(r"^[0-9a-fA-F]+$", color))


def is_valid_date_string(date_str: str, fmt: str = "YYYY-MM-DD") -> bool:
    """Validate a date string against a format.

    Supports formats: YYYY-MM-DD, MM/DD/YYYY, DD-MM-YYYY.
    """
    patterns = {
        "YYYY-MM-DD": r"^\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])$",
        "MM/DD/YYYY": r"^(?:0[1-9]|1[0-2])/(?:0[1-9]|[12]\d|3[01])/\d{4}$",
        "DD-MM-YYYY": r"^(?:0[1-9]|[12]\d|3[01])-(?:0[1-9]|1[0-2])-\d{4}$",
    }
    pattern = patterns.get(fmt)
    if pattern is None:
        raise ValueError(f"Unsupported date format: {fmt}")
    return bool(re.match(pattern, date_str))
