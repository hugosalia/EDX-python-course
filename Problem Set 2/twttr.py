def main():
    phrase_input = input("Input: ")
    print("Output: " + novowels(phrase_input))

def novowels(phrase):
    vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    new_phrase = ""
    for letter in phrase:
        if letter not in vowels:
            new_phrase = new_phrase + letter
    return new_phrase
        
main()