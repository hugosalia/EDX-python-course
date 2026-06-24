from hello import hello

def test_default():
    # If the function hello wasn't returning a value (ex.: only printing) this check would not work because we are checking a returning value.
    assert hello() == "hello, world"

def test_argument():
    assert hello("Hugo") == "hello, Hugo"
