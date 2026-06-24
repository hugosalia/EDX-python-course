#a = 1
#b = 2
#c = a + b
#print(c)

#x = input("What's x?")
#y = input("What's y?")
#z = int(x) + int(y)

#x = int(input("What's x?"))
#y = int(input("What's y?"))

x = float(input("What's x?"))
y = float(input("What's y?"))

# doc of round function: round (number[, ndigits]). In programming, generally, [] means something optional)
z = round(x + y)

#print(z)
# Below we going to separate 000 by commas to be friendly in view of big numbers
# print(f"{z:,}")

#w = round(x/y, 2)
#print(w)

# Below just a diferent way of doing the above
w = round(x/y, 2)
print (f"{w:.2f}")