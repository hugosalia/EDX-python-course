def main ():
    while True:
        fraction = (input("Fraction: "))
        try: 
            f_split = fraction.split('/')
            numerator = int(f_split[0])
            denominator = int(f_split[1])
            percentage = int(round(numerator/denominator , 2)*100)

        except (ValueError, ZeroDivisionError):
            pass

        else:
            if numerator < 0 or denominator < 0 or numerator > denominator:
                pass

            else:
                if percentage >= 99:
                    print ("F")

                elif percentage <= 1:
                    print ("E")

                else:
                    print(f"{percentage}%")

                break

main()