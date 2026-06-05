# Input a string
text = input("Enter a string: ")

# Count vowels
count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Number of vowels =", count)