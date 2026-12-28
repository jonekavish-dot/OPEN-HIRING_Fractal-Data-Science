# Fractal Analytics - Week 1, Day 4
# Exercise 3: Multiplication Table

# Accept a number from the user
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input: Please enter a valid integer.")
    raise SystemExit(1)

# Print the multiplication table from 1 to 10 using a for loop
print(f"\nMultiplication Table of {number}:")
for i in range(1, 11):
    print(f"{number} x {i:2d} = {number * i}")
