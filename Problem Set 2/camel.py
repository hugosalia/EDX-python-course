def main():
    camel_word = input("camelCase: ")
    snake_word = snakefy(camel_word)
    print(f"snake_case: {snake_word}")

def snakefy(word):
    # Locate the upper case letter, than lower it and adds a underline before it.
    s_word =""
    for letter in word:
        if letter.isupper() == True:
            s_word = s_word + "_" + letter.lower()
        else:
            s_word = s_word + letter
    return s_word
        
main()