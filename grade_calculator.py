# Ask the user to enter their percentage and convert it to a decimal number.
percentage = float(input("Enter the percentage: "))

# Check if the percentage is 90 or higher.
if percentage >= 90:
    # Assign the grade A for percentages from 90 to 100.
    grade = "A"

# Check if the percentage is at least 80 but less than 90.
elif percentage >= 80 and percentage < 90:
    # Assign the grade B for percentages from 80 to 89.
    grade = "B"

# Check if the percentage is at least 70 but less than 80.
elif percentage >= 70 and percentage < 80:
    # Assign the grade C for percentages from 70 to 79.
    grade = "C"

# Check if the percentage is at least 60 but less than 70.
elif percentage >= 60 and percentage < 70:
    # Assign the grade D for percentages from 60 to 69.
    grade = "D"

# Handle any percentage lower than 60.
else:
    # Assign the grade F for percentages below 60.
    grade = "F"

# Display the final letter grade to the user.
print(f"Your grade is {grade}")










