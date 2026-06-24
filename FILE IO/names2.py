# "r" for read. Is the default.
#with open("names.txt", "r") as file:
# readlines() is a method that reads all of the lines and return as a list.    
#    lines = file.readlines()

#for line in lines:
    # rstrip to remove the extra tab
#    print("hello,", line.rstrip())

# More compact
with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())