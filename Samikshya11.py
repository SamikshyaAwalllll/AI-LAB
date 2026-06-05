# Input age
age = int(input("Enter your age: "))

# Check voting eligibility
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# Check senior citizen status
if age >= 60:
    print("Senior citizen")
else:
    print("Not a senior citizen")