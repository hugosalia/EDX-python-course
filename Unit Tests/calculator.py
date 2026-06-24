def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))

def square(n):
    # wrong function on purpose: look at test_calculator
    return n+n

if __name__ == "__main__":
    main()