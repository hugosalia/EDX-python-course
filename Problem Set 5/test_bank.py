import bank
import pytest
# In cs50 it only accepts from bank import value.

def test_hello():
    assert bank.value("hello") == 100

def test_h():
    assert bank.value("halleluia") == 20

def test_no_h():
    assert bank.value("wowowo!") == 0

def test_int():
    assert isinstance(bank.value("hello"), int)

def test_cap():
    assert bank.value("Hello") == 100
    assert bank.value("Halleluia") == 20
