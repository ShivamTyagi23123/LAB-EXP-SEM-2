day = int(input("day="))
month = int(input("month="))
year = int(input("year="))

# Check days in month
if month in [1, 3, 5, 7, 8, 10, 12]:
    days_in_month = 31
elif month in [4, 6, 9, 11]:
    days_in_month = 30
elif month == 2:
    # Leap year check for February
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        days_in_month = 29
    else:
        days_in_month = 28

# Calculate next day
if day < days_in_month:
    day += 1
else:
    day = 1
    if month == 12:
        month = 1
        year += 1
    else:
        month += 1

print(f"O/P: day={day} month={month} year={year}")