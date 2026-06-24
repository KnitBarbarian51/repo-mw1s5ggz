"""Tests for string_utils module."""

import pytest

from src.utils.string_utils import (
    camel_to_snake,
    count_vowels,
    is_palindrome,
    mask_string,
    reverse,
    slugify,
    snake_to_camel,
    truncate,
    word_count,
    wrap_text,
)


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""


class TestIsPalindrome:
    def test_basic_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            truncate("test", -1)


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("  multiple   spaces  ") == "multiple-spaces"


class TestTruncateExtended:
    def test_max_length_shorter_than_suffix(self):
        assert truncate("hello world", 2) == "he"


class TestIsPalindromeExtended:
    def test_case_sensitive(self):
        assert is_palindrome("Aba", case_sensitive=True) is False
        assert is_palindrome("aba", case_sensitive=True) is True


class TestWordCount:
    def test_basic(self):
        result = word_count("the cat sat on the mat")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_with_punctuation(self):
        result = word_count("hello, hello world!")
        assert result["hello"] == 2

    def test_empty(self):
        assert word_count("") == {}


class TestCamelToSnake:
    def test_camel(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_acronym(self):
        assert camel_to_snake("getHTTPResponse") == "get_http_response"


class TestSnakeToCamel:
    def test_camel(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_pascal(self):
        assert snake_to_camel("snake_case", pascal=True) == "SnakeCase"

    def test_single_word(self):
        assert snake_to_camel("word") == "word"


class TestWrapText:
    def test_basic(self):
        result = wrap_text("the quick brown fox jumps over the lazy dog", 20)
        lines = result.split("\n")
        assert all(len(line) <= 20 for line in lines)

    def test_invalid_width_raises(self):
        with pytest.raises(ValueError):
            wrap_text("hello", 0)

    def test_empty(self):
        assert wrap_text("", 10) == ""


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("rhythms") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5


class TestMaskString:
    def test_basic(self):
        assert mask_string("1234567890", 4) == "******7890"

    def test_short_string(self):
        assert mask_string("abc", 4) == "abc"

    def test_custom_mask(self):
        assert mask_string("secret", 2, mask_char="#") == "####et"

    def test_negative_visible_raises(self):
        with pytest.raises(ValueError):
            mask_string("test", -1)

    def test_invalid_mask_char_raises(self):
        with pytest.raises(ValueError):
            mask_string("test", 2, mask_char="ab")
