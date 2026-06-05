# Input a string
text = input("Enter a string: ")

# Reverse string using for loop
reverse = ""

for ch in text:
    reverse = ch + reverse

print("Reversed string =", reverse)