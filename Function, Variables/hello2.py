# def main() is not needed, but is recommended and a convention
# in this way we can write a lot of functions and then in the end just call them out, not worrying with the order of them in the beginning.
# if i had not wirte main, hello should be in top.
def main():

    hello()
    name = input("What's your name? ")
    hello(name)

# If blank inside parenthesis, do not get parameters
# "world" is the default value. It's not needed.
def hello(to="world"):
        print("hello,", to)

main()

# All variables only exists inside the function that were defined. we call this a problem of a scope.