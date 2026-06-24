def main():
    greeting = input("Greeting: ")
    greeting_low = greeting.strip().lower()
    if greeting_low.startswith('hello') == True:
        print ("$0")
    elif greeting_low.startswith('h') == True:
        print ("$20")
    else:
        print("$100")

main()