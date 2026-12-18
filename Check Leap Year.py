# Apply the divisibility rules for leap years.
# Apply the divisibility rules for leap years.
# Use if and else to return True or False.

def check_leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    else:
        return False
year=int(input("Enter the year: "))
print(check_leap_year(year))

