#print("#")
#print("#")
#print("#")

def main():
#    print_column(3)
#    print_row(4)
    print_square(3)

# One big advantage of function is that, if you do not change the name, parameters, or return values, you can optimize it, anda leave the code unaltered.
#def print_column(height):
#    for _ in range(3):
#        print("#")

#def print_row(width):
#    print("?" * width)
def print_square(size):

    # First for for rows
    for i in range(size):

        # Second for for contrusct "bricks"
        for j in range(size):
            
            # Print brick
            print("#", end="")

        # print() when ends jumps to another line
        print()

main()

# The more concise one.
#def print_square(size):
#    for i in range(size):
#        print("#" * size)