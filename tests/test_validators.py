"""Tests for validators module."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date_string,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("name.surname@domain.co.uk") is True
        assert is_valid_email("user+tag@example.org") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("nodomain@") is False
        assert is_valid_email("@nodomain.com") is False
        assert is_valid_email("no spaces@test.com") is False
        assert is_valid_email("missing.at.sign") is False


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://www.example.com/path") is True
        assert is_valid_url("https://sub.domain.org/page?q=1") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("not a url") is False
        assert is_valid_url("http://") is False


class TestIsValidIpv4:
    def test_valid_ips(self):
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_ips(self):
        assert is_valid_ipv4("256.1.1.1") is False
        assert is_valid_ipv4("1.2.3") is False
        assert is_valid_ipv4("1.2.3.4.5") is False
        assert is_valid_ipv4("01.02.03.04") is False
        assert is_valid_ipv4("abc.def.ghi.jkl") is False


class TestIsValidPhone:
    def test_valid_us_phones(self):
        assert is_valid_phone("2125551234") is True
        assert is_valid_phone("+12125551234") is True
        assert is_valid_phone("(212) 555-1234") is True

    def test_invalid_us_phones(self):
        assert is_valid_phone("123") is False
        assert is_valid_phone("0125551234") is False

    def test_valid_uk_phone(self):
        assert is_valid_phone("+447911123456", country_code="UK") is True

    def test_generic_country(self):
        assert is_valid_phone("+491234567890", country_code="DE") is True

    def test_invalid_generic_phone(self):
        assert is_valid_phone("abc", country_code="DE") is False
        assert is_valid_phone("12", country_code="DE") is False


class TestIsValidCreditCard:
    def test_valid_card(self):
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_card_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_card_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_card(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("411111") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcd efgh ijkl mnop") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weak1pass!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAK1PASS!") is False

    def test_no_digit(self):
        assert is_strong_password("WeakPass!!") is False

    def test_no_special(self):
        assert is_strong_password("Weak1Pass") is False

    def test_custom_min_length(self):
        assert is_strong_password("Ab1!", min_length=4) is True

    def test_optional_requirements(self):
        assert (
            is_strong_password(
                "alllowercase",
                require_upper=False,
                require_digit=False,
                require_special=False,
            )
            is True
        )


class TestValidateRange:
    def test_within_range_inclusive(self):
        assert validate_range(5, min_val=0, max_val=10) is True

    def test_at_boundaries_inclusive(self):
        assert validate_range(0, min_val=0, max_val=10) is True
        assert validate_range(10, min_val=0, max_val=10) is True

    def test_outside_range(self):
        assert validate_range(-1, min_val=0, max_val=10) is False
        assert validate_range(11, min_val=0, max_val=10) is False

    def test_exclusive_boundaries(self):
        assert validate_range(0, min_val=0, inclusive=False) is False
        assert validate_range(10, max_val=10, inclusive=False) is False

    def test_no_bounds(self):
        assert validate_range(999999) is True

    def test_min_only(self):
        assert validate_range(5, min_val=3) is True
        assert validate_range(1, min_val=3) is False

    def test_max_only(self):
        assert validate_range(5, max_val=10) is True
        assert validate_range(15, max_val=10) is False


class TestIsValidHexColor:
    def test_valid_6_digit(self):
        assert is_valid_hex_color("#FF5733") is True
        assert is_valid_hex_color("FF5733") is True

    def test_valid_3_digit(self):
        assert is_valid_hex_color("#FFF") is True
        assert is_valid_hex_color("abc") is True

    def test_invalid_colors(self):
        assert is_valid_hex_color("#GGG") is False
        assert is_valid_hex_color("12345") is False
        assert is_valid_hex_color("") is False
        assert is_valid_hex_color("#12") is False


class TestIsValidDateString:
    def test_valid_yyyy_mm_dd(self):
        assert is_valid_date_string("2024-01-15") is True

    def test_invalid_yyyy_mm_dd(self):
        assert is_valid_date_string("2024-13-01") is False
        assert is_valid_date_string("2024-00-15") is False

    def test_valid_mm_dd_yyyy(self):
        assert is_valid_date_string("01/15/2024", fmt="MM/DD/YYYY") is True

    def test_valid_dd_mm_yyyy(self):
        assert is_valid_date_string("15-01-2024", fmt="DD-MM-YYYY") is True

    def test_unsupported_format_raises(self):
        with pytest.raises(ValueError, match="Unsupported"):
            is_valid_date_string("2024-01-15", fmt="YYYY/MM/DD")
