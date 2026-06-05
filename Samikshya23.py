# Function to check leap year
def is_leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    else:
        return False

# Input year
y = int(input("Enter a year: "))

# Check and print result
if is_leap_year(y):
    print("Leap Year")
else:
    print("Not a Leap Year")