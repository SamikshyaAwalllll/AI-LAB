# Function to count vowels and consonants
def count_vowels_consonants(text):
    vowels = "aeiou"
    v_count = 0
    c_count = 0

    for ch in text.lower():
        if ch.isalpha():   # only letters
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1

    return v_count, c_count

# Input string
s = input("Enter a string: ")

# Get results
v, c = count_vowels_consonants(s)

# Output
print("Vowels =", v)
print("Consonants =", c)