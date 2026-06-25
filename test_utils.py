from utils import greet, add, is_palindrome


def test_greet():
    assert greet("Alice") == "Hello, Alice!"


def test_add():
    assert add(2, 3) == 5
    assert add(0, 0) == 0


def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("Racecar") is True
    assert is_palindrome("hello") is False
