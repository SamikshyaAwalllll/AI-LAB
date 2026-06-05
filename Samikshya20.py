# Function to calculate sum from 1 to n using loop
def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

# Input number
n = int(input("Enter a number: "))

# Call function and print result
print("Sum =", sum_to_n(n))