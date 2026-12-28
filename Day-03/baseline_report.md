# Fractal Analytics – Week 1, Day 3 Report

## Challenge Details

- **Domain:** AI & Data Intelligence
- **Organization:** Fractal Analytics
- **Challenge Name:** Fractal Data Science / Analytics Challenges
- **Challenge ID:** 29
- **Week:** 1
- **Day:** 3
- **Activity:** Variables, Data Types and Input/Output

## 1. Objective

The objective of this activity was to practise fundamental Python concepts including variables, core built-in data types, user input, type conversion, formatted output, and safe arithmetic error handling by implementing three standalone Python programs.

## 2. Concepts Learned

- Declaring and naming Python variables clearly using `snake_case`.
- Working with core Python data types: `str` (string), `int` (integer), `float` (floating-point number), and `bool` (boolean).
- Inspecting variable data types at runtime using the built-in `type()` function.
- Reading user input with `input()` and cleaning string input with `.strip()`.
- Converting string inputs to numeric types using `int()` and `float()`, and handling invalid conversions using `try`/`except ValueError`.
- Formatting structured output using Python f-strings (`f"..."`), including decimal precision (`:.2f`) and representation formatting (`!r`).
- Performing arithmetic operations (`+`, `-`, `*`, `/`, `%`) and guarding against division and modulus by zero using conditional statements.

## 3. Programs Implemented

| S. No. | File | Description | Status |
|---|---|---|---|
| 1 | `01_variables_datatypes.py` | Demonstrates string, integer, float, and boolean variables, prints their values, and verifies their types with `type()`. | Completed and tested |
| 2 | `02_student_details.py` | Interactive program accepting student name, age, department, college name, and CGPA, converting types, validating basic ranges, and displaying a formatted student profile. | Completed and tested |
| 3 | `03_simple_calculator.py` | Accepts two numeric values and performs addition, subtraction, multiplication, division, and modulus while safely handling division/modulus by zero and invalid numeric input. | Completed and tested |

## 4. Tools and Technologies

- **Operating System:** Windows 11
- **Programming Language:** Python 3.14.3
- **Virtual Environment:** `.venv` (`D:\OPEN HIRING\Fractal-Data-Science\.venv\Scripts\python.exe`)
- **Code Editor:** Visual Studio Code
- **Version Control:** Git and GitHub

## 5. Execution Results

All three programs were executed and verified using the project's `.venv` Python 3.14.3 interpreter.

> **Note:** All student names, ages, college/department details, and CGPA values used in Programs 1 and 2 are sample demonstration values created solely to test program behavior and formatting, not verified personal records.

### Program 1: `01_variables_datatypes.py`

```text
=== Variables and Data Types ===

String Variables:
student_name   = 'Kavish' | Type: <class 'str'>
challenge_name = 'Fractal Data Science / Analytics Challenges' | Type: <class 'str'>

Integer Variables:
week_number = 1 | Type: <class 'int'>
day_number  = 3 | Type: <class 'int'>
age         = 20 | Type: <class 'int'>

Float Variables:
cgpa           = 8.65 | Type: <class 'float'>
python_version = 3.14 | Type: <class 'float'>

Boolean Variables:
is_enrolled         = True | Type: <class 'bool'>
has_completed_week1 = False | Type: <class 'bool'>
```

### Program 2: `02_student_details.py`

- **Normal test (sample inputs: `Kavish`, `20`, `Computer Science and Engineering`, `Bannari Amman Institute of Technology`, `8.65`):**

```text
==========================================
             STUDENT PROFILE
==========================================
Name         : Kavish
Age          : 20 years
Department   : Computer Science and Engineering
College Name : Bannari Amman Institute of Technology
CGPA         : 8.65 / 10.00
==========================================
```

- **Range validation test (sample CGPA `11.5`):** `Invalid input: CGPA must be between 0.0 and 10.0.`
- **Type conversion error test (sample age `twenty`):** `Invalid input: Age must be a whole number.` (Exit code: `1`)

### Program 3: `03_simple_calculator.py`

- **Normal test (`15`, `4`):**

```text
=== Simple Calculator ===

--- Results ---
Addition       : 15.0 + 4.0 = 19.0
Subtraction    : 15.0 - 4.0 = 11.0
Multiplication : 15.0 * 4.0 = 60.0
Division       : 15.0 / 4.0 = 3.75
Modulus        : 15.0 % 4.0 = 3.0
```

- **Division by zero test (`10`, `0`):**

```text
=== Simple Calculator ===

--- Results ---
Addition       : 10.0 + 0.0 = 10.0
Subtraction    : 10.0 - 0.0 = 10.0
Multiplication : 10.0 * 0.0 = 0.0
Division       : Cannot divide by zero.
Modulus        : Cannot compute modulus by zero.
```

- **Negative and decimal test (`-7.5`, `2.5`):**

```text
Addition       : -7.5 + 2.5 = -5.0
Subtraction    : -7.5 - 2.5 = -10.0
Multiplication : -7.5 * 2.5 = -18.75
Division       : -7.5 / 2.5 = -3.0
Modulus        : -7.5 % 2.5 = 0.0
```

- **Invalid numeric input test (`abc`, `5`):** `Invalid input: Please enter valid numeric values.` (Exit code: `1`)

## 6. Learning Outcomes

- Confirmed how Python dynamically infers and stores `str`, `int`, `float`, and `bool` types.
- Learned to verify variable types programmatically using `type()`.
- Gained practical experience converting raw string input from `input()` into `int` and `float` safely.
- Practised building clean, readable console output using f-strings and formatting specifiers.
- Learned to prevent runtime crashes (`ValueError` and `ZeroDivisionError`) using `try`/`except` blocks and conditional checks.

## 7. Challenges Faced

- Ensuring both division (`/`) and modulus (`%`) operations are protected when the second number is `0`, since Python raises `ZeroDivisionError` for both.
- Handling invalid non-numeric user input cleanly without exposing raw Python tracebacks.
- Choosing sensible validation boundaries (e.g., positive age and CGPA between `0.0` and `10.0`) while keeping the code beginner-friendly.

## 8. Conclusion

The Week 1, Day 3 objectives were completed successfully. All three Python programs were implemented inside `Day-03/`, executed with the existing `.venv` Python 3.14.3 environment, and verified against both normal and invalid/edge-case inputs. This strengthened core skills in Python variables, data types, type conversion, formatted output, and defensive input handling.
