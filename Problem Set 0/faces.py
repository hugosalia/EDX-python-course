# list of emojis come from https://unicode.org/emoji/charts/full-emoji-list.html
# take ou the plus sign and put 000 after U, and a side bar \ before
def convert(text):
    new_text = text.replace(":)","\U0001F642")
    new_text = new_text.replace(":(","\U0001F641")
    return new_text

def main():
    phrase = input("How is your day?")
    print(convert(phrase))

main()