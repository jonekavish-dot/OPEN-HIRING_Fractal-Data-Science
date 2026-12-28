# Fractal Analytics - Week 1, Day 4
# Exercise 5: Prime Number Checker

# Accept an integer from the user
try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("Invalid input: Please enter a valid integer.")
    raise SystemExit(1)

# Numbers less than 2 are not prime
if number < 2:
    print(f"{number} is not a prime number.")
else:
    # Assume the number is prime until a divisor is found
    is_prime = True

    # Only check divisors up to the square root of the number
    limit = int(number ** 0.5) + 1
    for divisor in range(2, limit):
        if number % divisor == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")
