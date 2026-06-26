"""Comprehensive tests for validators module."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    sanitize_input,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("user.name@domain.org") is True
        assert is_valid_email("user+tag@sub.domain.co") is True
        assert is_valid_email("test123@test.io") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("no-at-sign") is False
        assert is_valid_email("@domain.com") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("user@.com") is False
        assert is_valid_email("user@domain") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)
        with pytest.raises(TypeError):
            is_valid_email(None)


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://www.example.com") is True
        assert is_valid_url("https://example.com/path/to/page") is True
        assert is_valid_url("http://sub.domain.co.uk") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("ftp://files.example.com") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("http://") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(123)


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("1234567890") is True
        assert is_valid_phone("(123) 456-7890") is True
        assert is_valid_phone("+11234567890") is True
        assert is_valid_phone("123-456-7890") is True

    def test_invalid_phones(self):
        assert is_valid_phone("") is False
        assert is_valid_phone("123") is False
        assert is_valid_phone("abcdefghij") is False
        assert is_valid_phone("123456789") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(1234567890)


class TestIsValidIp:
    def test_valid_ips(self):
        assert is_valid_ip("192.168.1.1") is True
        assert is_valid_ip("0.0.0.0") is True
        assert is_valid_ip("255.255.255.255") is True
        assert is_valid_ip("10.0.0.1") is True

    def test_invalid_ips(self):
        assert is_valid_ip("") is False
        assert is_valid_ip("256.1.1.1") is False
        assert is_valid_ip("1.2.3") is False
        assert is_valid_ip("1.2.3.4.5") is False
        assert is_valid_ip("1.2.3.abc") is False
        assert is_valid_ip("01.02.03.04") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ip(192)


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("Passw0rd!") is True
        assert is_strong_password("MyS3cur3P@ss") is True
        assert is_strong_password("Abcdefg1!") is True

    def test_weak_passwords(self):
        assert is_strong_password("short1!") is False  # too short
        assert is_strong_password("alllowercase1!") is False  # no uppercase
        assert is_strong_password("ALLUPPERCASE1!") is False  # no lowercase
        assert is_strong_password("NoDigits!!") is False  # no digit
        assert is_strong_password("NoSpecial1") is False  # no special char

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345678)


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date("2023-01-15") is True
        assert is_valid_date("2024-02-29") is True  # leap year
        assert is_valid_date("2000-12-31") is True

    def test_invalid_dates(self):
        assert is_valid_date("") is False
        assert is_valid_date("2023-13-01") is False  # month > 12
        assert is_valid_date("2023-00-01") is False  # month 0
        assert is_valid_date("2023-02-30") is False  # Feb 30
        assert is_valid_date("2023-02-29") is False  # not a leap year
        assert is_valid_date("23-01-15") is False  # wrong format
        assert is_valid_date("2023/01/15") is False  # wrong separator

    def test_leap_year_handling(self):
        assert is_valid_date("2000-02-29") is True  # divisible by 400
        assert is_valid_date("1900-02-29") is False  # divisible by 100 not 400
        assert is_valid_date("2024-02-29") is True  # divisible by 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_date(20230115)


class TestSanitizeInput:
    def test_removes_dangerous_chars(self):
        assert sanitize_input("<script>alert('xss')</script>") == "scriptalert(xss)script"
        assert sanitize_input('Hello "world"') == "Hello world"
        assert sanitize_input("path/to\\file") == "pathtofile"

    def test_strips_whitespace(self):
        assert sanitize_input("  hello  ") == "hello"

    def test_safe_input_unchanged(self):
        assert sanitize_input("Hello World") == "Hello World"
        assert sanitize_input("test123") == "test123"

    def test_type_error(self):
        with pytest.raises(TypeError):
            sanitize_input(123)
