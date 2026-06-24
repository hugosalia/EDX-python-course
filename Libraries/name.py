import sys

# sys.argv interfere on the command line (is a command-line argument). What it does is that when you call the command python name.py
# and you type something right after it, sys.argv will understand that.
# If you put sys.argv([1]) you have to write something right after and it will catch the first word that you propmt.
# If you do not put anything you will get a IndexError.

try:
    print("helo, my name is", sys.argv[1])
    # In the example above, you can type on the terminal python name.py Hugo
except IndexError:
    print("Too few arguments")



