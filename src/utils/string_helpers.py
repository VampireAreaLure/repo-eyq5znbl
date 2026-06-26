"""String utility functions."""


def reverse_string(s):
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def is_palindrome(s):
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s):
    """Count the number of vowels in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return sum(1 for char in s.lower() if char in "aeiou")


def count_consonants(s):
    """Count the number of consonants in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return sum(1 for char in s.lower() if char.isalpha() and char not in "aeiou")


def truncate(s, max_length, suffix="..."):
    """Truncate a string to max_length, adding suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def snake_to_camel(s):
    """Convert snake_case to camelCase."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    components = s.split("_")
    return components[0] + "".join(x.capitalize() for x in components[1:])


def camel_to_snake(s):
    """Convert camelCase to snake_case."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    result = []
    for i, char in enumerate(s):
        if char.isupper() and i > 0:
            result.append("_")
        result.append(char.lower())
    return "".join(result)


def remove_duplicates(s):
    """Remove duplicate characters while preserving order."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return "".join(result)
