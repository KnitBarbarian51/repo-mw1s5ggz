"""Tests for shared utility modules (_patterns, _validation, _base_collection)."""

import pytest

from src.utils._base_collection import BaseListCollection
from src.utils._patterns import (
    EMAIL_ANCHORED,
    EMAIL_UNANCHORED,
    NON_ALNUM,
    NON_LETTER_DIGIT,
    URL_ANCHORED,
    URL_UNANCHORED,
)
from src.utils._validation import (
    extract_words,
    require_all_int,
    require_int,
    require_non_empty,
)


class TestRequireNonEmpty:
    def test_raises_on_empty(self):
        with pytest.raises(ValueError, match="Cannot calculate mean of empty list"):
            require_non_empty([], "mean")

    def test_passes_on_non_empty(self):
        require_non_empty([1, 2], "mean")


class TestRequireInt:
    def test_raises_on_float(self):
        with pytest.raises(TypeError, match="n must be an integer"):
            require_int(3.5)

    def test_passes_on_int(self):
        require_int(5)

    def test_raises_on_string(self):
        with pytest.raises(TypeError):
            require_int("hello")


class TestRequireAllInt:
    def test_raises_on_non_int(self):
        with pytest.raises(TypeError, match="Both arguments must be integers"):
            require_all_int(1, 2.5)

    def test_passes_on_all_int(self):
        require_all_int(1, 2, 3)


class TestExtractWords:
    def test_basic(self):
        assert extract_words("Hello World") == ["hello", "world"]

    def test_with_punctuation(self):
        assert extract_words("hello, world!") == ["hello", "world"]

    def test_empty_string(self):
        assert extract_words("") == []

    def test_only_punctuation(self):
        assert extract_words("!@#$%") == []


class TestPatterns:
    def test_email_anchored_valid(self):
        assert EMAIL_ANCHORED.match("user@example.com")

    def test_email_anchored_invalid(self):
        assert not EMAIL_ANCHORED.match("not-an-email")

    def test_email_unanchored_findall(self):
        assert EMAIL_UNANCHORED.findall("Contact alice@b.com today") == ["alice@b.com"]

    def test_url_anchored_valid(self):
        assert URL_ANCHORED.match("https://example.com")

    def test_url_anchored_invalid(self):
        assert not URL_ANCHORED.match("not-a-url")

    def test_url_unanchored_findall(self):
        result = URL_UNANCHORED.findall("Visit https://example.com now")
        assert result == ["https://example.com"]

    def test_non_alnum(self):
        assert NON_ALNUM.sub("", "hello!") == "hello"

    def test_non_letter_digit(self):
        assert NON_LETTER_DIGIT.sub("", "a1 b2!") == "a1b2"


class TestBaseListCollection:
    def test_empty_on_init(self):
        c = BaseListCollection()
        assert c.is_empty() is True
        assert c.size() == 0

    def test_clear(self):
        c = BaseListCollection()
        c._items.append(1)
        c._items.append(2)
        assert c.size() == 2
        c.clear()
        assert c.is_empty() is True
