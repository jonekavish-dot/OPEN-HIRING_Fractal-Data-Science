# Fractal Analytics - Week 1, Day 4
# Exercise 1: Even or Odd

# Accept an integer from the user
try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("Invalid input: Please enter a valid integer.")
    raise SystemExit(1)

# A number divisible by 2 with remainder 0 is even; otherwise it is odd
if number % 2 == 0:
    print(f"{number} is an Even number.")
else:
    print(f"{number} is an Odd number.")
