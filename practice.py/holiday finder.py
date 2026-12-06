
date = input()

day = int(date[:2])
month = int(date[3:])

months = [31, 28, 31, 30, 31, 30,
          31, 31, 30, 31, 30, 31]

weekdays = ["Thursday", "Friday", "Saturday",
            "Sunday", "Monday", "Tuesday", "Wednesday"]

if month < 1 or month > 12 or day < 1 or day > months[month - 1]:
    print("Invalid Date")
else:
    n = day

    for i in range(month - 1):
        n += months[i]

    weekday = weekdays[(n - 1) % 7]

    if weekday == "Saturday" or weekday == "Sunday":
        print(weekday, "Day", n, "Holiday")
    else:
        print(weekday, "Day", n, "Working")
