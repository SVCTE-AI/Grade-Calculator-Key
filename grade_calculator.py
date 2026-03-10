# Ask the user to enter their percentage and convert it to a decimal number.
percentage = float(input("Enter the percentage: "))  # get the student's percentage grade from the user

# Check if the percentage entered is outside the valid range.
if percentage < 0 or percentage > 100:
    print("Invalid percentage entered.")  # display an error if the number is not between 0 and 100

# If the percentage is valid, determine the grade.
else:

    # Check for an A+ grade.
    if percentage >= 97:
        grade = "A+"  # assign A+ for percentages from 97–100
        message = "Outstanding work!"

    # Check for an A grade.
    elif percentage >= 93:
        grade = "A"  # assign A for percentages from 93–96
        message = "Excellent job!"

    # Check for an A- grade.
    elif percentage >= 90:
        grade = "A-"  # assign A- for percentages from 90–92
        message = "Great work!"

    # Check for a B+ grade.
    elif percentage >= 87:
        grade = "B+"  # assign B+ for percentages from 87–89
        message = "Very good work!"

    # Check for a B grade.
    elif percentage >= 83:
        grade = "B"  # assign B for percentages from 83–86
        message = "Nice job!"

    # Check for a B- grade.
    elif percentage >= 80:
        grade = "B-"  # assign B- for percentages from 80–82
        message = "Good effort!"

    # Check for a C+ grade.
    elif percentage >= 77:
        grade = "C+"  # assign C+ for percentages from 77–79
        message = "You're doing okay!"

    # Check for a C grade.
    elif percentage >= 73:
        grade = "C"  # assign C for percentages from 73–76
        message = "Keep improving!"

    # Check for a C- grade.
    elif percentage >= 70:
        grade = "C-"  # assign C- for percentages from 70–72
        message = "You're passing, but keep studying!"

    # Check for a D grade.
    elif percentage >= 60:
        grade = "D"  # assign D for percentages from 60–69
        message = "You should review the material."

    # Handle percentages below 60.
    else:
        grade = "F"  # assign F for percentages below 60
        message = "You may need to study more."

    # Display the final letter grade.
    print(f"Your grade is {grade}")  # show the calculated letter grade

    # Display the custom message based on the grade.
    print(message)  # show encouragement or feedback based on the result
