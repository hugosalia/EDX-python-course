# Reimplementation of "Problem set 5"/bank.py


def main():
    greeting = input("Greeting: ")

    print(f"${value(greeting)}")


def value(greeting):

    greeting_low = greeting.strip().lower()

    if greeting_low.startswith("hello") == True:
        return 0

    elif greeting_low.startswith("h") == True:
        return 20

    else:
        return 100


if __name__ == "__main__":
    main()
