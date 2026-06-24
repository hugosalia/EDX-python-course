def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Verifying if is alfanumeric.
    if s.isalnum():
        # Verifying if it's lenght has a minimum of 2 characters and a maximum of 6 characters.
        if 2 <= len(s) <= 6:
            # If it's alfabetic the conditions are already satisfied.
            if s.isalpha():
                return True
            else:
                # Verifying if starts with at least two letters.
                if s[:2].isalpha():
                    # Ensuring that numbers are in the end, and does not start with zero.
                    for char in s:
                        #print(char)
                        if char.isnumeric():
                            if s[s.index(char):].isnumeric() and char!="0":
                                return True
                            else:
                                return False
                else:
                    return False
        else:
            return False
    else:
        return False

if __name__ == "__main__":
    main()