# Fractal Analytics – Week 1, Day 4 Report

## Challenge Details

- **Domain:** AI & Data Intelligence
- **Organization:** Fractal Analytics
- **Challenge Name:** Fractal Data Science / Analytics Challenges
- **Challenge ID:** 29
- **Week:** 1
- **Day:** 4
- **Activity:** Five Conditional and Loop Exercises

## 1. Objective

The objective of this activity was to strengthen logical thinking and control-flow skills by implementing and thoroughly testing five beginner-level Python exercises using conditional statements (`if`, `elif`, `else`) and `for` loops.

## 2. Concepts Covered

- Conditional branching using `if`, `elif`, and `else`.
- Comparison and logical operators (`==`, `>=`, `<`, `and`).
- Arithmetic modulus operator (`%`) for divisibility checks.
- Iteration using `for` loops and the `range()` function.
- Accumulator pattern for iterative factorial computation (`factorial *= i`).
- Early loop termination using `break` and boolean flag variables (`is_prime`).
- Optimizing primality checking by testing divisors only up to `int(number ** 0.5) + 1`.
- Input validation and error handling with `try`/`except ValueError`.

## 3. Five Exercises and Their Descriptions

| S. No. | File | Exercise | Description | Status |
|---|---|---|---|---|
| 1 | `01_even_odd.py` | Even or Odd | Accepts an integer and determines whether it is even or odd using the modulus operator (`number % 2 == 0`). | Completed and tested |
| 2 | `02_largest_number.py` | Largest of Three Numbers | Accepts three numbers (as `float`, supporting both integers and decimals) and finds the largest using conditional statements, including handling equal numbers. | Completed and tested |
| 3 | `03_multiplication_table.py` | Multiplication Table | Accepts an integer and prints its formatted multiplication table from 1 to 10 using a `for` loop. | Completed and tested |
| 4 | `04_factorial.py` | Factorial | Accepts a non-negative integer and computes its factorial iteratively using a `for` loop. Handles negative input and non-integer input safely. | Completed and tested |
| 5 | `05_prime_number.py` | Prime Number Checker | Accepts an integer and checks whether it is prime using a `for` loop up to the square root and conditional checks. Handles numbers less than 2 correctly. | Completed and tested |

## 4. Testing Performed

Every program was executed using the project's `.venv` Python 3.14.3 interpreter with both normal inputs and key edge cases:

- **`01_even_odd.py`:** Positive even (`8`), positive odd (`7`), zero (`0`), negative even (`-4`), negative odd (`-9`), and non-integer input (`abc`).
- **`02_largest_number.py`:** Largest in middle (`12, 45, 23`), largest first (`50, 10, 20`), largest last (`5, 9, 30`), all negative (`-5, -2, -10`), all equal (`7, 7, 7`), two tied for largest (`15, 15, 10`), and decimal values (`3.14, 3.1415, 2.71`).
- **`03_multiplication_table.py`:** Positive integer (`5`), zero (`0`), and negative integer (`-3`).
- **`04_factorial.py`:** Normal positive integers (`5`, `10`), base cases (`0`, `1`), negative integer (`-4`), and non-integer input (`xyz`).
- **`05_prime_number.py`:** Prime numbers (`2`, `7`, `29`), composite numbers (`12`, `49`), and numbers less than 2 (`1`, `0`, `-5`).

## 5. Execution Results

### Exercise 1: `01_even_odd.py`

| Input | Actual Output | Result |
|---|---|---|
| `8` | `8 is an Even number.` | Pass |
| `7` | `7 is an Odd number.` | Pass |
| `0` | `0 is an Even number.` | Pass |
| `-4` | `-4 is an Even number.` | Pass |
| `-9` | `-9 is an Odd number.` | Pass |
| `abc` | `Invalid input: Please enter a valid integer.` | Pass |

### Exercise 2: `02_largest_number.py`

| Inputs | Actual Output | Result |
|---|---|---|
| `12, 45, 23` | `The largest number is: 45.0` | Pass |
| `50, 10, 20` | `The largest number is: 50.0` | Pass |
| `5, 9, 30` | `The largest number is: 30.0` | Pass |
| `-5, -2, -10` | `The largest number is: -2.0` | Pass |
| `7, 7, 7` | `All three numbers are equal: 7.0` | Pass |
| `15, 15, 10` | `The largest number is: 15.0` | Pass |
| `3.14, 3.1415, 2.71` | `The largest number is: 3.1415` | Pass |

### Exercise 3: `03_multiplication_table.py`

Sample output for input `5`:

```text
Multiplication Table of 5:
5 x  1 = 5
5 x  2 = 10
5 x  3 = 15
5 x  4 = 20
5 x  5 = 25
5 x  6 = 30
5 x  7 = 35
5 x  8 = 40
5 x  9 = 45
5 x 10 = 50
```

Zero (`0`) and negative (`-3`) inputs also produced exact 1-to-10 tables (`0 x 1 = 0` through `0 x 10 = 0`, and `-3 x 1 = -3` through `-3 x 10 = -30`).

### Exercise 4: `04_factorial.py`

| Input | Actual Output | Result |
|---|---|---|
| `5` | `The factorial of 5 is: 120` | Pass |
| `0` | `The factorial of 0 is: 1` | Pass |
| `1` | `The factorial of 1 is: 1` | Pass |
| `10` | `The factorial of 10 is: 3628800` | Pass |
| `-4` | `Invalid input: Factorial is not defined for negative numbers.` | Pass |
| `xyz` | `Invalid input: Please enter a valid integer.` | Pass |

### Exercise 5: `05_prime_number.py`

| Input | Actual Output | Result |
|---|---|---|
| `7` | `7 is a prime number.` | Pass |
| `12` | `12 is not a prime number.` | Pass |
| `2` | `2 is a prime number.` | Pass |
| `1` | `1 is not a prime number.` | Pass |
| `0` | `0 is not a prime number.` | Pass |
| `-5` | `-5 is not a prime number.` | Pass |
| `29` | `29 is a prime number.` | Pass |
| `49` | `49 is not a prime number.` | Pass |

## 6. Learning Outcomes

- Gained confidence applying `if`/`elif`/`else` logic to handle multiple branches and ties cleanly.
- Strengthened understanding of `for` loops and `range()` boundaries (especially inclusive upper bounds with `+ 1`).
- Learned why `0! = 1` works naturally with an accumulator initialized to `1` and `range(1, 0 + 1)` being empty.
- Understood why prime checks only need to test divisors up to the square root of the number and can stop early with `break`.
- Practised systematic test-case design covering normal values, boundary values, negative inputs, and invalid text input.

## 7. Challenges Faced

- Ensuring boundary values such as `0`, `1`, and `2` are handled correctly in both factorial and prime-number logic.
- Handling tied values and negative numbers properly in the largest-of-three comparison (using `>=` and checking all-equal separately).
- Testing square-number composites such as `49` (`7 × 7`) to confirm the square-root loop bound (`int(number ** 0.5) + 1`) is inclusive.

## 8. Conclusion

All five Day 4 conditional and loop exercises were implemented cleanly inside `Day-04/` with beginner-friendly comments and input validation. Every exercise passed all normal and edge-case tests when executed in the project's `.venv` Python 3.14.3 environment.
