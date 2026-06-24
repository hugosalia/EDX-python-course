def main ():
    while True:
        try:
            fraction = (input("Fraction: "))
            percentage = convert(fraction)
            break

        except(ValueError, ZeroDivisionError):
            pass
        
    print(gauge(percentage))

def convert(fraction):

    f_split = fraction.split('/')
    numerator = int(f_split[0])
    denominator = int(f_split[1])
    percentage = int(round(numerator/denominator , 2)*100)
    
    if numerator < 0 or denominator < 0 or numerator > denominator:
        raise ValueError
    
    else:
        return percentage

def gauge(percentage):

    if percentage >= 99:
        return "F"

    elif percentage <= 1:
        return "E"

    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()