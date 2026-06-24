import pytest

from fuel import convert, gauge

def test_if_num():
    with pytest.raises(ValueError):
        convert("a/b")

def test_if_neg():
    with pytest.raises(ValueError):
        convert("-2/3")

def test_if_dec():
    with pytest.raises(ValueError):
        convert("10/2")

def test_div_zero():
    with pytest.raises(ZeroDivisionError):
        convert("10/0")

def test_correct():
    assert convert("200/1000") == 20

def test_E():
    assert gauge(1) == "E"

def test_F():
    assert gauge(99) == "F"

def test_perc():
    assert gauge(40) == "40%"
