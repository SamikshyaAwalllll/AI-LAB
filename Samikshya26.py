# Function to reverse a string using loop
def reverse_string(text):
    rev = ""
    for ch in text:
        rev = ch + rev
    return rev

# Input string
s = input("Enter a string: ")

# Output result
print("Reversed string =", reverse_string(s))