#names = []
#
#for _ in range(3):
#    names.append(input("What's your name? "))
#
#
#for name in sorted(names):
#    print(f"helo, {name}")
#
# IO saves your input insted of loses when you type them.

name = input("What's your name? ")

# open needs the name of file you want to open and optionally what you want to do. "w" stands for write.
# It can create files if they not exist.
# file = open("names.txt", "w")
# If we type Hermione, Harry, Ron in sequence it will overwrite

# "a" will append different of "w"
file = open("names.txt", "a")

file.write(f"{name}\n")

# You could not call close but is good practice.
file.close()

# More pythonic is with:
# with open("names2.txt", "a") as file:
#    file.write(f"{name}\n")


