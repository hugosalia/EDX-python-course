def main():

    hello("World")
    goodbye("World")

def hello(name):
    print(f"hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")

# Even if you import only hello in other program, it will still use main() because the code must use main().
# To correct this, we use:
if __name__ == "__main__":
    main()

# __name__ is a variable that is automatically set by Python to be "main" when you run a file from the command line as by running python say2.py
# if we run now in say2.py, main() will not be running because it was not called by terminal. Only say2.py was called.