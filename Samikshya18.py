# Input a string
text = input("Enter a string: ")

# Convert to lowercase for proper comparison
text = text.lower()

# Reverse the string
reversed_text = ""

for ch in text:
    reversed_text = ch + reversed_text

# Check palindrome
if text == reversed_text:
    print("Palindrome")
else:
    print("Not a palindrome")