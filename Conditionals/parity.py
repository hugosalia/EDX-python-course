# % reaminder of a division called module operator
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
#    if n %2 == 0:
#        return True
#    else:
#        return False    

#    return True if n % 2 == 0 else False

    return n % 2 == 0

# A boolean value i binary, True or Flase

main()