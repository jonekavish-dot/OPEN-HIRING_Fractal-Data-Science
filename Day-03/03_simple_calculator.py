# Fractal Analytics - Week 1, Day 3
# Program 3: Simple Calculator

print("=== Simple Calculator ===")

# Accept two numbers and convert them to float
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
except ValueError:
    print("Invalid input: Please enter valid numeric values.")
    raise SystemExit(1)

# Perform arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

print()
print("--- Results ---")
print(f"Addition       : {num1} + {num2} = {addition}")
print(f"Subtraction    : {num1} - {num2} = {subtraction}")
print(f"Multiplication : {num1} * {num2} = {multiplication}")

# Handle division and modulus by zero safely
if num2 != 0:
    division = num1 / num2
    modulus = num1 % num2
    print(f"Division       : {num1} / {num2} = {division}")
    print(f"Modulus        : {num1} % {num2} = {modulus}")
else:
    print("Division       : Cannot divide by zero.")
    print("Modulus        : Cannot compute modulus by zero.")
