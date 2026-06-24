def main():
    answer = input("What is the Answer of the Great Question of Life, the Universe, and Everything? ")
    answer_low = answer.lower().strip()
    if answer_low == "42" or answer_low == "forty-two" or answer_low == "forty two":
        print("Yes")
    else:
        print("No")

main()