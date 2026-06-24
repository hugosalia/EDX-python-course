# If we take only commentaries (Ask... and Say...) below, it shows the pseudocode, a previous intent of the program.
"""
Another type of comment

"""
# Ask user for their name.
name = input ("What's your name? ")

# Remove whitespace from str (left and right only). Strip is a method, functions applied to str in this case.
name = name.strip()

# Capitalize user's name
#name = name.capitalize()

# Capitalize user's name and surname
name = name.title()

# We could do name = name.strip().title()
# Or name = input ("What's your name? ").strip().title()

# Split user's name into first name and last name, by a space
first, last =  name.split(" ")

# Say hello to user. Below we have some ways
#print("hello, " + name)
#print("hello,", name)
#print ("hello, ", end="") #mudando o valor default de end de \n para nada.
#print (name)

# f tells python to format in a special way this string
# print (f"hello, {name}")
print (f"hello, {first}")

# documentation of print
# print (*objects, sep=' ', end='\n', file=sys.stdout, flush = False)
# o que vem dentro do print são ditos parâmetros.
#*object significa que pode ser qualquer número de objetos (string)
# sep=' ' significa que ao separar por vírula argumentos, automaticamente será colocado um espaço no print
#\n significa new line (pula a linha)


