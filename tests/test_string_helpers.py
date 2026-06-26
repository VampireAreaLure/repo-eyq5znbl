"""Comprehensive tests for string_helpers module."""

import pytest

from src.utils.string_helpers import (
    camel_to_snake,
    capitalize_words,
    count_consonants,
    count_vowels,
    is_palindrome,
    remove_duplicates,
    reverse_string,
    snake_to_camel,
    truncate,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"
        assert reverse_string("") == ""
        assert reverse_string("a") == "a"

    def test_type_error(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestIsPalindrome:
    def test_palindromes(self):
        assert is_palindrome("racecar") is True
        assert is_palindrome("A man a plan a canal Panama") is True
        assert is_palindrome("") is True

    def test_non_palindromes(self):
        assert is_palindrome("hello") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"
        assert capitalize_words("the quick brown fox") == "The Quick Brown Fox"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_type_error(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2
        assert count_vowels("aeiou") == 5
        assert count_vowels("xyz") == 0

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_vowels(123)


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3
        assert count_consonants("aeiou") == 0
        assert count_consonants("xyz") == 3

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_consonants(123)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."
        assert truncate("hello world", 5) == "he..."

    def test_custom_suffix(self):
        assert truncate("hello world", 7, suffix="~") == "hello ~"

    def test_invalid_max_length(self):
        with pytest.raises(ValueError):
            truncate("hello", 2, suffix="...")

    def test_type_error(self):
        with pytest.raises(TypeError):
            truncate(123, 10)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_type_error(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_type_error(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("hello") == "helo"
        assert remove_duplicates("aabbcc") == "abc"
        assert remove_duplicates("") == ""

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_type_error(self):
        with pytest.raises(TypeError):
            remove_duplicates(123)
