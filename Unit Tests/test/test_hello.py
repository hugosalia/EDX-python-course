# Now we have the test_hello.py in a folder calle test.
# So we need to have a empty file called __init__.py in that folder, so python recognizes this folder as a package.
# pytest test to test all tests on the folder.

from hello import hello

def test_default():
    assert hello() == "hello, world"

def test_argument():
    assert hello("Hugo") == "hello, Hugo"
