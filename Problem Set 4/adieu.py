import inflect

def main():
    names=[]
    while True :
        try:
            names.append(input("Name: "))

        except EOFError:
            print()
            break
    print("Adieu, adieu, to " + inflect.engine().join(names))
    
main()