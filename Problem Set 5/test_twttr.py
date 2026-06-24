import pytest

from twttr import shorten

def test_all_vowels():
    assert shorten("aeiouAEIOU") == ""

def test_lower_vowels():
    assert shorten("aeiou") == ""

def test_cap_vowels():
    assert shorten("AEIOU") == ""

def test_no_vowels():
    assert shorten("mnhbgfvtr12345?:>") == "mnhbgfvtr12345?:>"

