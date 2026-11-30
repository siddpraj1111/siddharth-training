leap_year = int(input("Enter the year you want to check: "))

if (leap_year % 4 == 0 and leap_year % 100 == 0):
    print(f'{leap_year} is a leap year')
else:
    print(f'{leap_year} is not a leap year')    
