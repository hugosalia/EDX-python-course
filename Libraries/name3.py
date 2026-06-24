import sys

#Check for errors
if len(sys.argv) < 2:
    sys.exit("Too few arguments")


# Print name tags
for arg in sys.argv[1:]:
    print("helo, my name is", arg)

# pypi.org you can download packages (third-party libraries)
# pip is a installer from python to install packages