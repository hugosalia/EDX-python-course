import sys


#Check for errors
if len(sys.argv) < 2:
    #print("Too few arguments")
    #sys.exit() just exit the program before run other things
    sys.exit("Too few arguments")
elif len(sys.argv) > 2:
    #print("Too many arguments")
    sys.exit("Too many arguments")


# Print name tags    
#else:
#    print("helo, my name is", sys.argv[1])
print("helo, my name is", sys.argv[1])


# Obs.: If you put quotes between a full name, it will understand as only one element of the list.
# Example: "Hugo Salia" will no get the "Too many arguments" line.