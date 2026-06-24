# replace: str.replace(old, new[, count])
# old: Required. String to be replaced.
# new: Optional. String to replace the old one.
# count: Optional. Number of old occurrences to replace.
def main():
    phrase = input("What do you want to talk about? ")
    print(phrase.replace(" ", "..."))

main()