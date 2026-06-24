# Global variable: outside and before the functions
emoticon = "v.v"

def main():
    
    # To access and change global variable you need to ucalls global before.
    # It's not truly recommended, because global variable normally are used as something static.
    global emoticon
    say("is anyone there?")
    emoticon = ":D"
    say("Oh, hi!")


def say(phrase):
    # Side effect is anything that change while our function is running, and that not corresponds to the return value of the function.
    # In this case the side effect is print in the terminal.
    # In the previous case was to change de global variable emoticon.
    print(phrase + " " + emoticon)
    
main()