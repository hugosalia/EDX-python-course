def main():

    menu = {
        "Baja Taco": 4.25,
        "Burrito": 7.50,
        "Bowl": 8.50,
        "Nachos": 11.00,
        "Quesadilla": 8.50,
        "Super Burrito": 8.50,
        "Super Quesadilla": 9.50,
        "Taco": 3.00,
        "Tortilla Salad": 8.00,
    }
    
    # When you put period after the number, python identifies the number as a float. If not, is identified as a int.
    # Here is not necessary, because for python int + float = float
    total = 0
    # On Windows you have to press ctrl -z and then Enter. In macOS or Linux ctrl -d works to end the program.
    print("Digit the itens that you want. Press ctrl -d to finish your order.")

    while True:
        try:
            item = input("Item: ").title()
            total = (menu[item] + total)
            print(f"${total:.2f}")

        except KeyError:
            pass
        # Below we catch the ctrl -d aspect to break the loop and finish the program.
        except EOFError:
            break


main()
