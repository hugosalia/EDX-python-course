names = []

# Remember "r" is default.
with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")

# More compact but without retaining the stored info in names.
#with open("names.txt") as file:
#    for line in sorted(file):
#        print("hello,", line)