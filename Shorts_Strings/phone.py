def main():
    phone = "617-495-1000"
    # Below will print only the part you want, based on the index of the elemnts of the string.
    # But remember: the term associated to the first index is added and the last one not.
    print(phone[0:3])
    print(phone[:3])
    print(phone[8:12])
    print(phone[8:])
    # If you wnat move backwards.
    phone = "+55 617-495-1000"
    print(phone[-4:])




main()