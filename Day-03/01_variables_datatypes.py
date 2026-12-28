# Fractal Analytics - Week 1, Day 3
# Program 1: Variables and Data Types
# Note: All values below are sample demonstration data, not verified personal records.

# String variable (text)
student_name = "Kavish"
challenge_name = "Fractal Data Science / Analytics Challenges"

# Integer variable (whole number)
week_number = 1
day_number = 3
age = 20

# Float variable (decimal number)
cgpa = 8.65
python_version = 3.14

# Boolean variable (True or False)
is_enrolled = True
has_completed_week1 = False

# Display variable values and their data types using type()
print("=== Variables and Data Types ===")
print()

print("String Variables:")
print(f"student_name   = {student_name!r} | Type: {type(student_name)}")
print(f"challenge_name = {challenge_name!r} | Type: {type(challenge_name)}")
print()

print("Integer Variables:")
print(f"week_number = {week_number} | Type: {type(week_number)}")
print(f"day_number  = {day_number} | Type: {type(day_number)}")
print(f"age         = {age} | Type: {type(age)}")
print()

print("Float Variables:")
print(f"cgpa           = {cgpa} | Type: {type(cgpa)}")
print(f"python_version = {python_version} | Type: {type(python_version)}")
print()

print("Boolean Variables:")
print(f"is_enrolled         = {is_enrolled} | Type: {type(is_enrolled)}")
print(f"has_completed_week1 = {has_completed_week1} | Type: {type(has_completed_week1)}")
