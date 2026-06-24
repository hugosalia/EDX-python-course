def main():
    name = input("What's your name? ")
    print(hello(name))

# default = "world"
def hello(to="world"):
    return f"hello, {to}"

if __name__ == "__main__":
    main()