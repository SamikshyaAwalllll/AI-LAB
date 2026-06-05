# Function to find maximum in a list
def find_max(lst):
    max_val = lst[0]
    for num in lst:
        if num > max_val:
            max_val = num
    return max_val

# Function to find minimum in a list
def find_min(lst):
    min_val = lst[0]
    for num in lst:
        if num < min_val:
            min_val = num
    return min_val

# Input list from user
nums = list(map(int, input("Enter numbers separated by space: ").split()))

# Output results
print("Maximum =", find_max(nums))
print("Minimum =", find_min(nums))