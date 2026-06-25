def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Return the sum of two numbers."""
    return a + b


def is_palindrome(s: str) -> bool:
    """Return True if the string is a palindrome, ignoring case."""
    s = s.lower()
    return s == s[::-1]
