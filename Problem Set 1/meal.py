def main():
    time = input("What time is it? ")
# To check the value of time converted to hours float, we can just remove the # below
#    print(f"{convert(time)}")
    if 7 <= convert(time) <= 8:
        print("breakfast time")
    if 12 <= convert(time) <= 13:
        print("lunch time")
    if 18 <= convert(time) <= 19:
        print("dinner time")



def convert(t):
    hour, min = t.split(":")
    hour = float(hour)
    # If we want to convert hours and minutes to only hours format the minutes must be divided by 60, as 1 hour equals 60 minutes
    min = float(min)/60
    return hour + min


if __name__ == "__main__":
    main()