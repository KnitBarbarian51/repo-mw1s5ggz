"""Tests for text_processing module."""

import pytest

from src.utils.text_processing import (
    caesar_cipher,
    char_frequency,
    extract_emails,
    extract_numbers,
    extract_urls,
    find_repeated_words,
    levenshtein_distance,
    ngrams,
    normalize_whitespace,
    remove_html_tags,
    sentence_tokenize,
    text_similarity,
)


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact alice@example.com") == ["alice@example.com"]

    def test_multiple_emails(self):
        text = "Send to a@b.com and c@d.org please"
        assert extract_emails(text) == ["a@b.com", "c@d.org"]

    def test_no_emails(self):
        assert extract_emails("No emails here") == []


class TestExtractUrls:
    def test_http_url(self):
        text = "Visit http://example.com for info"
        assert extract_urls(text) == ["http://example.com"]

    def test_https_url(self):
        text = "Go to https://secure.example.com/page?q=1"
        urls = extract_urls(text)
        assert len(urls) == 1
        assert urls[0].startswith("https://")

    def test_no_urls(self):
        assert extract_urls("Just text") == []


class TestExtractNumbers:
    def test_integers_and_floats(self):
        result = extract_numbers("There are 3 cats and 2.5 dogs")
        assert result == [3.0, 2.5]

    def test_negative_numbers(self):
        result = extract_numbers("Temperature: -5 degrees")
        assert -5.0 in result

    def test_no_numbers(self):
        assert extract_numbers("no numbers here") == []


class TestRemoveHtmlTags:
    def test_basic_tags(self):
        assert remove_html_tags("<p>Hello</p>") == "Hello"

    def test_nested_tags(self):
        assert remove_html_tags("<div><b>Bold</b> text</div>") == "Bold text"

    def test_no_tags(self):
        assert remove_html_tags("Plain text") == "Plain text"

    def test_html_comments_removed(self):
        assert remove_html_tags("before<!-- comment -->after") == "beforeafter"

    def test_multiline_comment_removed(self):
        html = "A<!-- multi\nline\ncomment -->B"
        assert remove_html_tags(html) == "AB"

    def test_unclosed_tag_at_end(self):
        assert remove_html_tags("Hello <script") == "Hello "


class TestNormalizeWhitespace:
    def test_multiple_spaces(self):
        assert normalize_whitespace("hello   world") == "hello world"

    def test_tabs_and_newlines(self):
        assert normalize_whitespace("hello\t\nworld") == "hello world"

    def test_leading_trailing(self):
        assert normalize_whitespace("  hello  ") == "hello"


class TestCharFrequency:
    def test_basic(self):
        freq = char_frequency("aab")
        assert freq == {"a": 2, "b": 1}

    def test_case_insensitive(self):
        freq = char_frequency("AaBb", case_sensitive=False)
        assert freq == {"a": 2, "b": 2}

    def test_case_sensitive(self):
        freq = char_frequency("AaBb", case_sensitive=True)
        assert freq == {"A": 1, "a": 1, "B": 1, "b": 1}

    def test_ignores_whitespace(self):
        freq = char_frequency("a b")
        assert " " not in freq


class TestNgrams:
    def test_bigrams(self):
        result = ngrams("the quick brown fox", 2)
        assert result == [("the", "quick"), ("quick", "brown"), ("brown", "fox")]

    def test_unigrams(self):
        result = ngrams("hello world", 1)
        assert result == [("hello",), ("world",)]

    def test_n_greater_than_words(self):
        result = ngrams("short", 3)
        assert result == []

    def test_invalid_n_raises(self):
        with pytest.raises(ValueError, match="at least 1"):
            ngrams("text", 0)


class TestLevenshteinDistance:
    def test_identical_strings(self):
        assert levenshtein_distance("abc", "abc") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("abc", "abcd") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("abcd", "abc") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("abc", "axc") == 1

    def test_empty_string(self):
        assert levenshtein_distance("", "abc") == 3
        assert levenshtein_distance("abc", "") == 3

    def test_both_empty(self):
        assert levenshtein_distance("", "") == 0

    def test_kitten_sitting(self):
        assert levenshtein_distance("kitten", "sitting") == 3


class TestCaesarCipher:
    def test_encrypt(self):
        assert caesar_cipher("abc", 3) == "def"

    def test_decrypt(self):
        assert caesar_cipher("def", 3, decrypt=True) == "abc"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_preserves_case(self):
        assert caesar_cipher("Hello", 1) == "Ifmmp"

    def test_non_alpha_unchanged(self):
        assert caesar_cipher("Hello, World!", 5) == "Mjqqt, Btwqi!"


class TestSentenceTokenize:
    def test_basic(self):
        result = sentence_tokenize("Hello. World! How?")
        assert result == ["Hello.", "World!", "How?"]

    def test_single_sentence(self):
        result = sentence_tokenize("Just one sentence.")
        assert result == ["Just one sentence."]

    def test_empty_string(self):
        result = sentence_tokenize("")
        assert result == []


class TestFindRepeatedWords:
    def test_basic(self):
        result = find_repeated_words("the cat and the dog and the bird")
        assert "the" in result
        assert "and" in result

    def test_no_repeats(self):
        result = find_repeated_words("each word unique here")
        assert result == []


class TestTextSimilarity:
    def test_identical_texts(self):
        assert text_similarity("hello world", "hello world") == 1.0

    def test_completely_different(self):
        assert text_similarity("hello world", "foo bar") == 0.0

    def test_partial_overlap(self):
        sim = text_similarity("the cat sat", "the dog sat")
        assert 0.0 < sim < 1.0

    def test_both_empty(self):
        assert text_similarity("", "") == 1.0

    def test_one_empty(self):
        assert text_similarity("hello", "") == 0.0
        assert text_similarity("", "hello") == 0.0
