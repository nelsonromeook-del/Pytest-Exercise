import pytest
from lib.palindrome import longest_palindromic_substring

# Basic cases
def test_basic_palindromes():
    assert longest_palindromic_substring("babad") in ["bab", "aba"]
    assert longest_palindromic_substring("cbbd") == "bb"
    assert longest_palindromic_substring("a") == "a"
    assert longest_palindromic_substring("ac") in ["a", "c"]

# Edge cases
def test_empty_string():
    assert longest_palindromic_substring("") == ""

def test_single_character():
    assert longest_palindromic_substring("z") == "z"

def test_no_palindrome_longer_than_one():
    assert longest_palindromic_substring("abc") in ["a", "b", "c"]

def test_entire_string_palindrome():
    assert longest_palindromic_substring("racecar") == "racecar"

def test_long_string():
    s = "a" * 1000 + "b" + "a" * 1000
    assert longest_palindromic_substring(s) == s

# Tricky cases
def test_multiple_palindromes_same_length():
    s = "abacdfgdcaba"
    assert longest_palindromic_substring(s) in ["aba", "cdc"]

def test_palindrome_at_end():
    assert longest_palindromic_substring("abcdd") == "dd"

def test_palindrome_at_start():
    assert longest_palindromic_substring("abbaefg") == "abba"