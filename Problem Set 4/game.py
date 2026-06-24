import random

def main():
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                break
        except ValueError:
            pass

    number = random.randint(1, level)
    while True:
        try:
            guess = int(input("Guess: "))
            if 0 < guess < number:
                print("Too small!")
            elif guess > number:
                print("Too large!")
            elif guess <= 0:
                pass
            else:
                print("Just right!")
                break
        except ValueError:
            pass
            
main()