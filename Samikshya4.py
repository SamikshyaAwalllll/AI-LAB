# Take a number as string input
num = input("Enter a number: ")

# Convert to different types
i = int(num)
f = float(num)
c = complex(num)

# Display values and types
print("Integer:", i, "Type:", type(i))
print("Float:", f, "Type:", type(f))
print("Complex:", c, "Type:", type(c))