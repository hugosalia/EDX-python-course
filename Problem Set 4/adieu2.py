def main():
    #print ("Press ctrl -z then enter (PC) or ctrl -d to exit")
    names=[]
    while True :
        try:
            print("Name: ")
            names.append(input("Name: "))

        except EOFError:
            print()
            break
        
    print()
    print (f"Adieu, adieu, to ", end="")

    if len(names) == 1:
        print(f"{ names[-1]}") 
    else:
        for name in names[:-2]:
            print (f"{name}, ", end="")

        print(f"{names [-2]} and {names[-1]}") 
        
main()