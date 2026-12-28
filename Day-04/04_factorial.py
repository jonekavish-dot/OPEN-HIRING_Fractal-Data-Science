# Fractal Analytics - Week 1, Day 4
# Exercise 4: Factorial

# Accept an integer from the user
try:
    number = int(input("Enter a non-negative integer: "))
except ValueError:
    print("Invalid input: Please enter a valid integer.")
    raise SystemExit(1)

# Handle invalid negative input
if number < 0:
    print("Invalid input: Factorial is not defined for negative numbers.")
else:
    # Calculate factorial using a for loop (0! and 1! are both 1)
    factorial = 1
    for i in range(1, number + 1):
        factorial *= i

    print(f"The factorial of {number} is: {factorial}")
