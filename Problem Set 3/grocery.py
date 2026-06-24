def main():
    #print ("Digit your items (Ctr -d / Ctrl -z and Enter to end the list): ")
    grocery = {}
    while True:
        try:
            item = input().upper()

            if item in grocery:
                grocery[item] = 1 + grocery[item]

            else:
                grocery[item] = 1
        
        except EOFError:
            break
    
    # Below we create a list of the keys sorted alphabetically.
    sorted_items = sorted(grocery, key=None, reverse=False)

    # Now we create a new dictionary but in the correct order. We can do it in two ways.

    #sorted_grocery = {}
    #for i in sorted_items:
    #    sorted_grocery[i] = grocery[i]

    sorted_grocery = {item: grocery[item] for item in sorted_items}

    for item in sorted_grocery:
        print(f"{grocery[item]} {item}")

main()
