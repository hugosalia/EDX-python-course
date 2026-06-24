"""
Little note about formating to readable programs. Python uses PEP 8 - Python ehanced proposal

pylint is a program that can do it. But is a lot of things that it lists.

example: pylint number.py

************* Module number
number.py:3:0: C0301: Line too long (103/100) (line-too-long)
number.py:7:0: C0301: Line too long (130/100) (line-too-long)
number.py:1:0: C0114: Missing module docstring (missing-module-docstring)

-----------------------------------
Your code has been rated at 4.00/10

Other more simple one is pycodestyle.
pycodestyle.pycqa.org  to look on documentation and PEP8

black is the most popular maybe nowadays. It just format to you authomatically. You can ctrl+z to see.
black.readthedocs.io

"""

# "print("hello world)
# I will result in a Syntax Error (lack of " at the end) that you need to resolve yourself on your code

# x = int(input("What's x? "))
# print(f"x is {x}")
# You can teste various types of input and you will see when input a string as "cat" it will comeback a ValueErrorn from terminal.

# To antecipate errors:
try:
    x = int(input("What's x? "))
    print(f"x is {x}")
except ValueError:
    print("x is not a integer")
