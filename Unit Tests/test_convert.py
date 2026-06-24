import pytest

from convert import convert


def test_conversion():
    assert convert(1) == 149597870700
    assert convert(50) == 7479893535000

def test_error():
    # Carefull with the syntax.
    with pytest.raises(TypeError):
        convert("1")

def test_float_conversion():
    # floats can give errors because of the size of the number, so you can tolerate some aproximation.
    # in the case that abs = 0.00001 or abs = 1e-5 we will have a error because of the tolerance expected is low and the value is out of it.
    assert convert(0.001) == pytest.approx(149597870.691, abs=1e-5)


