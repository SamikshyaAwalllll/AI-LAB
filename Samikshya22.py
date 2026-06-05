# Function to convert marks into grades
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

# Input marks
marks = int(input("Enter marks: "))

# Call function and print result
print("Grade:", get_grade(marks))