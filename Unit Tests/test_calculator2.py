import pytest
from calculator import square


# Use pytest teste_square2.py to test the function on terminal.
# pytest only gets the first error and than closes, so is best to test separetly each group of tests if we want to see all errors.
# Also is important to have simple few lines in tests because you do not want your test to have errors itself.
def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0

def test_str ():
    # from pytest library
    with pytest.raises(TypeError):
        # It will raise a error if a string is passed.
        square("cat")



