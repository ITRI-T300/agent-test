"""String utility tests."""


def reverse_string(s: str) -> str:
    """Return the reversed string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if the string is a palindrome."""
    return s.lower() == reverse_string(s).lower()


def count_vowels(s: str) -> int:
    """Count the number of vowels in the string."""
    vowels = "aeiouAEIOU"
    return sum(1 for c in s if c in vowels)