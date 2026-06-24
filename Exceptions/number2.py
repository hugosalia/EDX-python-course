
# "print("hello world)
# I will result in a Syntax Error (lack of " at the end) that you need to resolve yourself on your code

#x = int(input("What's x? "))
#print(f"x is {x}")
# You can teste various types of input and you will see when input a string as "cat" it will comeback a ValueErrorn from terminal.

# To antecipate errors:
#try:
#    x = int(input("What's x? "))
#    print(f"x is {x}")
#except ValueError:
#    print("x is not a integer")
#This works! But below not.

#try:
#    x = int(input("What's x? "))
#except ValueError:
#    print("x is not a integer")

#print (f"x is {x}")

# NameError: name 'x' is not defined
# In the last case of number.py, the program printed only x that was a integer. The exception case came after.
# Now it tries to print a value of x that can not exists if you digit a string like "cat". A ValueError is assign to x after *try and *except block execute.


#try:
#    x = int(input("What's x? "))
#except ValueError:
#    print("x is not a integer")
#else:
#    print (f"x is {x}")
    # else fix the NameError the try gets x correct. It works!
    # Carefull! else is acossiated with try, not except.

def main():
    x = get_int("What's x? ")
    print(f"x is {x}")

# Passing the parameter prompt, allows us to use the function in the more generecally way.
def get_int(prompt):
    while True:
        try:
            x = int(input(prompt))
        except ValueError:
            print("x is not a integer")
        else:
            #break
            return x
            # "break" or "return" could be inside "try" also.
    #return x

# More concisely:

#def get_int():
#    while True:
#        try:
#            return int(input("What's x? "))
#        except ValueError:
#            print("x is not a integer")

# "pass" inside "except" will just do nothing and foment the loop to continue.

main()