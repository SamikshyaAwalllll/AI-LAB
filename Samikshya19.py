# Function to check even or odd
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Input number
n = int(input("Enter a number: "))

# Call function and print result
print(check_even_odd(n))