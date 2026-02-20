date_input = input("Tarixi daxil edin (DD/MM/YYYY): ")
day = int(date_input[0:2])
month = int(date_input[3:5])
year = int(date_input[6:10])
if month in [1, 3, 5, 7, 8, 10, 12]:
    month_days = 31
elif month in [4, 6, 9, 11]:
    month_days = 30
elif month == 2:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        month_days = 29
    else:
        month_days = 28
else:
    month_days = 0 
if month_days == 0 or day > month_days or month > 12:
    print("Yanlış tarix daxil edilib!")
else:
    if day < month_days:
        day += 1
    else:
        day = 1
        if month == 12:
            month = 1
            year += 1
        else:
            month += 1
    print(f"Növbəti gün: {day:02d}/{month:02d}/{year}")
