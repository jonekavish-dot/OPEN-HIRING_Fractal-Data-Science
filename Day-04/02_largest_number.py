# Fractal Analytics - Week 1, Day 4
# Exercise 2: Largest of Three Numbers

# Accept three numbers from the user
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))
except ValueError:
    print("Invalid input: Please enter valid numeric values.")
    raise SystemExit(1)

# Compare the three numbers using conditional statements
if num1 == num2 == num3:
    print(f"All three numbers are equal: {num1}")
elif num1 >= num2 and num1 >= num3:
    print(f"The largest number is: {num1}")
elif num2 >= num1 and num2 >= num3:
    print(f"The largest number is: {num2}")
else:
    print(f"The largest number is: {num3}")
