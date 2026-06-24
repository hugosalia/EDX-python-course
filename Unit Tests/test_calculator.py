from calculator import square

def main():
    test_square()

def test_square():
    # Do not print anything if calculator.py is correct but print if is incorrect.
    # Is goode practice to do two tests or more, because it has a probability that the program is correct in one test but not on another.
    # Example: return n + n instead n*n will return 2 in both cases.
    #if square(2) != 4:
        #print("2 squared was not 4")
    #if square(3) != 9:
    #    print("3 squared was not 9")

    # assert just assert if something is true
    try:
        assert square(2) == 4
    except AssertionError:
        print("2 squared was not 4")
    try:
        assert square(3) == 9
    except AssertionError:
        print("3 squared was not 9")
    try:
        assert square(-2) == 4
    except AssertionError:
        print("-2 squared was not 4")
    try:
        assert square(-3) == 9
    except AssertionError:
        print("-3 squared was not 9")
    try:
        assert square(0) == 0
    except AssertionError:
        print("0 squared was not 0")
    
    # catch an especify errors but there's too much lines.

if __name__ == "__main__":
    main()