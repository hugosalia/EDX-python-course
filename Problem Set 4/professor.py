import random

def main():
    level = get_level()
    operations = 0
    score = 0
    while operations < 10:
        x = generate_integer(level)
        y = generate_integer(level)
        tries = 0
        while tries < 3:
            try:
                guess = int(input(f"{x} + {y} = "))
                if guess == (x + y):
                    score += 1
                    break
                else:
                    raise ValueError
            except ValueError:
                print("EEE")
                tries += 1
                if tries == 3:
                    print (f"{x} + {y} = {x + y}")
        operations += 1

    print(f"Score: {score}")
            
def get_level():
    while True:
        level = input("Level: ")
        #for level in ["1", "2", "3"]
        if level == "1" or level == "2" or level == "3":
            return int(level)

def generate_integer(level):
    #i=1
    #while i <= level:
    #    max = i*10
    #    i = i+1

    if level == 1:
        return random.randint(0,9)
    else:
        return random.randint(10**(level-1),(10**level-1))

if __name__ == "__main__":
    main()