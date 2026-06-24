# Reimplementation of "Problem set 2"/twttr.py
def main():
    phrase_input = input("Input: ")
    print("Output: " + shorten(phrase_input))

def shorten(word):
    vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    new_phrase = ""
    for letter in word:
        if letter not in vowels:
            new_phrase = new_phrase + letter
    return new_phrase
        
if __name__ == "__main__":
    main()