def main():
    expression = input("Expression: ")
    x, y, z = expression.split(" ")
    x = int(x)
    z = int(z)
    match y:
        case "+":
            print(f"{(x+z):.1f}")
        case "-":
            print(f"{(x-z):.1f}")
        case "*":
            print(f"{(x*z):.1f}")
        case "/":
            if z == 0:
                print(f"You cannot divide a number by zero")
            else:
                print(f"{(x/z):.1f}")
   
main()