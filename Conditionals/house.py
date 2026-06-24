name  = input("What's your name? ")

#if name == "Harry":
#    print ("Gryffindor")
#elif name == "Hermione":
#    print ("Gryffindor")
#elif name == "Ron":
#    print ("Gryffindor")

#if name == "Harry" or name == "Hermione" or name  == "Ron":
#    print ("Gryffindor")
#elif name == "Draco":
#    print ("Slytherin")
#else:
#    print("Who?")

match name:
#    case "Harry":
#        print("Gryffindor")
#    case "Hermione":
#        print("Grynffidor")
#    case "Ron":
#        print("Gryffindor")
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
# For whathever other case put underline
    case _:
        print("Who?")
