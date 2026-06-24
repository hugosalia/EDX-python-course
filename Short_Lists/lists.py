list = ["a" , "b"]
print(list)
list.append("c")
print(list)
list.append(["d","e"])
print(list)
list.remove(["d","e"])
print(list)
list.extend(["d","e"])
print(list)
list.remove("c")
print(list)
list.insert(2, "c")
print(list)
list.reverse()
print(list)

# You can also put for loops inside lists. Example:

new_list = [letter.capitalize() for letter in list]
print(new_list)

# Also we can put if's

new_list = [letter.capitalize() for letter in list if letter == "a"]
print(new_list)

# In dictionaries is not different.

dict = {letter: letter for letter in list}
print(dict)

# Other methods:
# list.pop() remove the last item of the list and return it.
# list.clear() remove all.

