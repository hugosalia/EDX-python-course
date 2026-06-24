def main():

    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]

    while True:
        try:
            date = input("Date: ")

            periods = date.split(sep="/")

            month = int(periods[0])

            day = int(periods[1])

            year = int(periods[2])

            if len(periods) == 3 and 1 <= month <= 12 and 1 <= day <= 31:
                print(f"{year}-{month:02}-{day:02}")

                break

            else:
                pass

        except (ValueError, IndexError):
            try:
                periods = date.split(sep=", ")

                year = int(periods[1])

                month_day = periods[0].split(sep=" ")

                day = int(month_day[1])

                month = month_day[0]
                if (
                    len(periods) == 2
                    and len(month_day) == 2
                    and month in months
                    and 1 <= day <= 31
                ):
                    print(f"{year}-{(months.index(month)+1):02}-{day:02}")

                    break

                else:
                    pass

            except (ValueError, IndexError):
                pass


main()
