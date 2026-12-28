# Fractal Analytics - Week 1, Day 3
# Program 2: Student Details

# Collect student details from the user
name = input("Enter student name: ").strip()

try:
    age = int(input("Enter age: "))
except ValueError:
    print("Invalid input: Age must be a whole number.")
    raise SystemExit(1)

department = input("Enter department: ").strip()
college_name = input("Enter college name: ").strip()

try:
    cgpa = float(input("Enter CGPA: "))
except ValueError:
    print("Invalid input: CGPA must be a numeric value.")
    raise SystemExit(1)

# Validate basic value ranges
if age <= 0:
    print("Invalid input: Age must be greater than 0.")
elif cgpa < 0 or cgpa > 10:
    print("Invalid input: CGPA must be between 0.0 and 10.0.")
else:
    # Display the details in a formatted student profile
    print()
    print("=" * 42)
    print("             STUDENT PROFILE")
    print("=" * 42)
    print(f"Name         : {name}")
    print(f"Age          : {age} years")
    print(f"Department   : {department}")
    print(f"College Name : {college_name}")
    print(f"CGPA         : {cgpa:.2f} / 10.00")
    print("=" * 42)
