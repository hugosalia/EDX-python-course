from pyfiglet import Figlet
import random
import sys

figlet = Figlet()
list_fonts = figlet.getFonts()

def main():
    if len(sys.argv) == 1:
        inp = input("Input: ")

        figlet.setFont(font=random.choice(list_fonts))

        print("Output:\n" + figlet.renderText(inp))

    elif len(sys.argv) == 3:
        if (sys.argv[1] == "-f" or sys.argv[1] == "--font") and sys.argv[2] in list_fonts:
            inp = input("Input: ")

            figlet.setFont(font=sys.argv[2])

            print("Output:\n" + figlet.renderText(inp))
        else:
            sys.exit("Invalid usage")
    
    else:
        sys.exit("Invalid usage")

main()
