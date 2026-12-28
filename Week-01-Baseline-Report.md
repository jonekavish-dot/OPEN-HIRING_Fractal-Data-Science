# Fractal Analytics Open Hiring Challenge — Week 1 Baseline Report

## 1. Challenge Details

- **Domain:** Domain 1 — AI & Data Intelligence
- **Organizer:** Fractal Analytics
- **Challenge Name:** Fractal Data Science / Analytics Challenges
- **Challenge ID:** 29
- **Week:** 1 (Days 1–5)
- **Repository:** [OPEN-HIRING_Fractal-Data-Science](https://github.com/jonekavish-dot/OPEN-HIRING_Fractal-Data-Science)

## 2. Week 1 Objective

The objective of Week 1 was to establish a practical baseline in Python programming, configure a reproducible local environment (virtual environment and Jupyter Notebook), practise core variables, data types, input/output, conditionals, and loops, and maintain a clean, version-controlled GitHub repository with genuine supporting evidence.

## 3. Environment Setup

- **Operating System:** Windows 11
- **Programming Language:** Python 3.14.3
- **Virtual Environment:** `.venv` (`D:\OPEN HIRING\Fractal-Data-Science\.venv\Scripts\python.exe`)
- **Code Editor:** Visual Studio Code
- **Notebook Environment:** Jupyter Notebook 7.7.0 (IPython Kernel 7.4.0, IPython 9.19.1, JupyterLab 4.7.0, Jupyter Server 2.21.3)
- **Version Control:** Git (branch `main` tracking `origin/main`)
- **Remote Hosting:** GitHub

## 4. Day 1 Summary

**Activity:** Python Fundamentals and Baseline Assessment — [`Day-01/`](Day-01/) | [baseline_report.md](Day-01/baseline_report.md)

Implemented and tested five introductory Python scripts in Visual Studio Code, initialized Git, created the GitHub repository, and captured Day 1 evidence screenshots:

- `01_even_odd.py` — Check whether an integer is even or odd.
- `02_largest_number.py` — Find the largest among three integers.
- `03_sum_numbers.py` — Calculate the sum of the first N natural numbers.
- `04_count_vowels.py` — Count vowels in a given string.
- `05_average.py` — Calculate the average of five numbers.

## 5. Day 2 Summary

**Activity:** Jupyter Notebook Setup and Basic Data Analysis — [`Day-02/`](Day-02/) | [baseline_report.md](Day-02/baseline_report.md)

Configured the project `.venv`, installed Jupyter Notebook 7.7.0 and IPython Kernel, confirmed via `sys.version` and `sys.executable` that the notebook used `.venv`, and completed basic analysis on a **sample five-student dataset** inside [`01_python_data_science_basics.ipynb`](Day-02/01_python_data_science_basics.ipynb):

- **Sample Dataset:** Arun (85, B), Bala (72, C), Kavin (91, A), Ravi (68, C), Vijay (95, A).
- **Computed Statistics:** Total = `411`, Average = `82.2`, Highest = `95`, Lowest = `68`.
- **Students Above Average:** Arun, Kavin, and Vijay.
- **Repository Hygiene:** Added `.gitignore` excluding `.venv/`, `venv/`, `__pycache__/`, `*.py[cod]`, `.ipynb_checkpoints/`, `.vscode/`, and `.env`, and removed the tracked Jupyter checkpoint file.

## 6. Day 3 Summary

**Activity:** Variables, Data Types and Input/Output — [`Day-03/`](Day-03/) | [baseline_report.md](Day-03/baseline_report.md)

Implemented and verified three standalone Python scripts using `.venv\Scripts\python.exe`:

- `01_variables_datatypes.py` — Demonstrates `str`, `int`, `float`, and `bool` variables (sample demonstration values) and checks types using `type()`.
- `02_student_details.py` — Accepts student name, age, department, college name, and CGPA; validates numeric conversion and basic value ranges; displays a formatted profile. *(All test profiles recorded in the report are sample inputs, not verified personal records.)*
- `03_simple_calculator.py` — Performs addition, subtraction, multiplication, division, and modulus on two numbers, safely handling division/modulus by zero and invalid numeric input.

## 7. Day 4 Summary

**Activity:** Five Conditional and Loop Exercises — [`Day-04/`](Day-04/) | [baseline_report.md](Day-04/baseline_report.md)

Implemented five commented, beginner-friendly scripts using `if`/`elif`/`else` statements and `for` loops with input validation and edge-case testing:

- `01_even_odd.py` — Tested with `8`, `7`, `0`, `-4`, `-9`, and `abc`.
- `02_largest_number.py` — Tested with `(12, 45, 23)`, `(50, 10, 20)`, `(5, 9, 30)`, `(-5, -2, -10)`, `(7, 7, 7)`, `(15, 15, 10)`, and `(3.14, 3.1415, 2.71)`.
- `03_multiplication_table.py` — Tested with `5`, `0`, and `-3`.
- `04_factorial.py` — Tested with `5`, `0`, `1`, `10`, `-4`, and `xyz`.
- `05_prime_number.py` — Tested with `7`, `12`, `2`, `1`, `0`, `-5`, `29`, and `49`.

## 8. Day 5 Summary

**Activity:** GitHub Repository Validation, Baseline Documentation, and Final Polish

- Verified Git initialization, `origin` remote URL, `main` branch tracking, `.gitignore` rules, and clean tracked-file list (zero virtual environment, cache, checkpoint, or secret files committed).
- Consolidated Week 1 progress into this report (`Week-01-Baseline-Report.md`).
- Captured and pushed Day 3, Day 4, and Day 5 genuine evidence screenshots into [`Evidences/`](Evidences/).
- Added a root [`README.md`](README.md) landing page and performed a final Week 1 technical and documentation audit covering all 13 Python scripts, the Day 2 notebook, all daily reports, and repository hygiene.

## 9. GitHub Repository Information

- **Repository URL:** `https://github.com/jonekavish-dot/OPEN-HIRING_Fractal-Data-Science`
- **Remote Name:** `origin` (`https://github.com/jonekavish-dot/OPEN-HIRING_Fractal-Data-Science.git`)
- **Primary Branch:** `main` (tracking `origin/main`)
- **Repository Validation Checks:**
  - Local Git repository initialized: **Pass**
  - Remote `origin` matches expected GitHub URL: **Pass**
  - Branch `main` exists and tracks `origin/main`: **Pass**
  - All `Day-01/`–`Day-04/` folders, `Evidences/`, `.gitignore`, `README.md`, and `Week-01-Baseline-Report.md` present: **Pass**
  - `.gitignore` excludes `.venv/`, `venv/`, `__pycache__/`, `*.py[cod]`, `.ipynb_checkpoints/`, `.vscode/`, and `.env`: **Pass**
  - No `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`, `.env`, or credential files tracked: **Pass**

### Commit History Prior to Final Polish

- `405e886` — Add Week 1 Day 5 evidence screenshots
- `7035927` — Add Week 1 Day 4 evidence screenshots
- `28a4818` — Add Week 1 Day 3 evidence screenshots
- `e81fda6` — Complete Week 1 Days 3-5 Python fundamentals and baseline documentation
- `ea1ed57` — Update Day 2 report and add Git ignore rules
- `62a32a5` — Complete Week 1 Day 2 Jupyter data analysis exercises
- `e0a0ae8` — Update baseline report with Git and GitHub setup
- `df72c5d` — Renamed Evidence Pictures
- `3ab6ad2` — Complete Week 1 Day 1 Python baseline exercises

## 10. Tools and Technologies Used

- Python 3.14.3
- Jupyter Notebook 7.7.0 & IPython Kernel 7.4.0
- Visual Studio Code
- Python virtual environment (`.venv`)
- Windows 11 & PowerShell
- Git and GitHub
- Markdown

## 11. Skills Acquired

- Writing, running, and organizing standalone Python scripts across daily folders.
- Working with core data types (`str`, `int`, `float`, `bool`) and verifying types with `type()`.
- Accepting user input, converting numeric types (`int()`, `float()`), and formatting console output with f-strings.
- Defensive programming using `try`/`except ValueError` and zero-division guards.
- Applying conditional logic (`if`, `elif`, `else`) and loops (`for`, `range()`, `break`).
- Performing basic list-based dataset statistics in Jupyter Notebook (`sum()`, `len()`, `min()`, `max()`).
- Managing isolated `.venv` environments, Git workflows, `.gitignore` rules, and Markdown documentation.

## 12. Challenges Faced and Solutions

| Challenge | Solution |
|---|---|
| Jupyter created `.ipynb_checkpoints/` inside `Day-02/`, which was initially committed on Day 2. | Added `.ipynb_checkpoints/` (along with `.venv/`, `__pycache__/`, `.vscode/`, and `.env`) to `.gitignore` and removed the checkpoint from Git tracking (`ea1ed57`). |
| Edge cases in Day 3 and Day 4 programs (division/modulus by zero, negative factorials, values `< 2` in primality checks, square composites like `49`, tied comparisons, and non-numeric input). | Added conditional guards, inclusive square-root bounds (`int(number ** 0.5) + 1`), `try`/`except ValueError`, and tested each boundary case explicitly. |
| Large batch push of Day 3–4 PNG screenshots hit an `HTTP 408` upload timeout. | Increased `http.postBuffer` to `524288000` and pushed commits individually (`28a4818`, then `7035927`). |

## 13. Overall Baseline Assessment

| Skill Area | Week 1 Status |
|---|---|
| Python syntax & script organization | Practised |
| Variables, data types & `type()` | Completed |
| User input, type conversion & f-string output | Completed |
| Arithmetic operations & zero-division handling | Completed |
| Conditional statements (`if`/`elif`/`else`) | Completed |
| Loops (`for`, `range()`, `break`) | Completed |
| String operations & basic problem-solving | Practised |
| Basic list-based dataset statistics (Jupyter) | Completed |
| Python `.venv` & Jupyter Notebook setup | Completed |
| Git & GitHub workflow (including `.gitignore`) | Completed |
| Data libraries, cleaning, and visualization | Not yet started (planned for Week 2) |

## Evidence Index

All 21 screenshots in [`Evidences/`](Evidences/) are verified non-empty, unique-hash PNG files:

| Day | File |
|---|---|
| **Day 1** | [`Day-01-Python-Environment.png`](Evidences/Day-01-Python-Environment.png), [`Day-01-Program-Execution.png`](Evidences/Day-01-Program-Execution.png), [`Day-01-Baseline-Report-Part1.png`](Evidences/Day-01-Baseline-Report-Part1.png), [`Day-01-Baseline-Report-Part2.png`](Evidences/Day-01-Baseline-Report-Part2.png) |
| **Day 2** | [`Day-02-Python-Environment.png`](Evidences/Day-02-Python-Environment.png), [`Day-02-Dataset-Statistics.png`](Evidences/Day-02-Dataset-Statistics.png), [`Day-02-Student-Grading.png`](Evidences/Day-02-Student-Grading.png), [`Day-02-Above-Average-Analysis.png`](Evidences/Day-02-Above-Average-Analysis.png) |
| **Day 3** | [`Day-03-Variables-DataTypes.png`](Evidences/Day-03-Variables-DataTypes.png), [`Day-03-Student-Details.png`](Evidences/Day-03-Student-Details.png), [`Day-03-Simple-Calculator.png`](Evidences/Day-03-Simple-Calculator.png) |
| **Day 4** | [`Day-04-Even-Odd.png`](Evidences/Day-04-Even-Odd.png), [`Day-04-Largest-Number.png`](Evidences/Day-04-Largest-Number.png), [`Day-04-Multiplication-Table.png`](Evidences/Day-04-Multiplication-Table.png), [`Day-04-Factorial.png`](Evidences/Day-04-Factorial.png), [`Day-04-Prime-Number.png`](Evidences/Day-04-Prime-Number.png) |
| **Day 5** | [`Day-05-GitHub-Repository.png`](Evidences/Day-05-GitHub-Repository.png), [`Day-05-Git-Commit-Push.png`](Evidences/Day-05-Git-Commit-Push.png), [`Day-05-Week-01-Baseline-Report-Part1.png`](Evidences/Day-05-Week-01-Baseline-Report-Part1.png), [`Day-05-Week-01-Baseline-Report-Part2.png`](Evidences/Day-05-Week-01-Baseline-Report-Part2.png), [`Day-05-Week-01-Baseline-Report-Part3.png`](Evidences/Day-05-Week-01-Baseline-Report-Part3.png) |

## 14. Conclusion

Week 1 (Days 1–5) of the Fractal Analytics Open Hiring Challenge is complete. All 13 Python scripts across Days 1, 3, and 4 compile and execute correctly, the Day 2 Jupyter Notebook contains valid metadata and saved outputs tied to the `.venv` interpreter, all daily reports and this consolidated baseline report are consistent, and genuine evidence screenshots for every day are stored in GitHub. **Week 2 is the next planned phase and has not yet started.**
