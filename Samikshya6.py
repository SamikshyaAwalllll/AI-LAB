# Given values
price = 250
quantity = 5
discount = 10 / 100
tax = 13 / 100

# Calculate total price
total = price * quantity

# Calculate discounted price
discounted_price = total - (total * discount)

# Add tax
final_cost = discounted_price + (discounted_price * tax)

# Display results
print("Total Price =", total)
print("Discounted Price =", discounted_price)
print("Final Cost after Tax =", final_cost)