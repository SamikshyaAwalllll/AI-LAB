# Function to print multiplication table
def multiplication_table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

# Input number
num = int(input("Enter a number: "))

# Call function
multiplication_table(num)