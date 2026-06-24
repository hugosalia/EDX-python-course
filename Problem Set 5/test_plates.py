import pytest
from plates import is_valid


def test_length():
    assert is_valid("CD12356") == False
    assert is_valid("C") == False

def test_alphan():
    assert is_valid("CD*212") == False

def test_starts_two_str():
    assert is_valid("C1234") == False

def test_numbers_on_end():
    assert is_valid("CD12D3") == False

def test_not_starts_zero():
    assert is_valid("XS0123") == False
