# Fractal Analytics Open Hiring Challenge — Week 1 Baseline Report

## 1. Challenge Details

- **Domain:** AI & Data Intelligence
- **Organizer:** Fractal Analytics
- **Challenge Name:** Fractal Data Science / Analytics Challenges
- **Challenge ID:** 29
- **Week:** 1 (Days 1–5)
- **Repository:** [OPEN-HIRING_Fractal-Data-Science](https://github.com/jonekavish-dot/OPEN-HIRING_Fractal-Data-Science)

## 2. Week 1 Objective

The objective of Week 1 was to establish a solid baseline in Python programming, set up a reproducible data science environment (virtual environment and Jupyter Notebook), practise core control-flow and input/output fundamentals, and maintain a clean, version-controlled GitHub repository documenting all progress and evidence.

## 3. Environment Setup

- **Operating System:** Windows 11
- **Programming Language:** Python 3.14.3
- **Virtual Environment:** `.venv` (`D:\OPEN HIRING\Fractal-Data-Science\.venv\Scripts\python.exe`)
- **Code Editor:** Visual Studio Code
- **Notebook Environment:** Jupyter Notebook 7.7.0 (IPython Kernel 7.4.0, IPython 9.19.1, JupyterLab 4.7.0, Jupyter Server 2.21.3)
- **Version Control:** Git (branch `main` tracking `origin/main`)
- **Remote Hosting:** GitHub

## 4. Day 1 Summary

**Activity:** Python Fundamentals and Baseline Assessment (`Day-01/`)

Established a practical baseline in Python programming by building and testing five introductory scripts in Visual Studio Code, initializing Git, creating the GitHub repository, and capturing evidence screenshots:

- `01_even_odd.py` — Check whether a number is even or odd.
- `02_largest_number.py` — Find the largest among three numbers.
- `03_sum_numbers.py` — Calculate the sum of first N natural numbers.
- `04_count_vowels.py` — Count vowels in a given string.
- `05_average.py` — Calculate the average of five numbers.
- `baseline_report.md` — Day 1 documentation covering topics, tools, learning outcomes, baseline assessment, and plan.
- Evidence saved in `Evidences/`: `Day-01-Baseline-Report-Part1.png`, `Day-01-Baseline-Report-Part2.png`, `Day-01-Program-Execution.png`, `Day-01-Python-Environment.png`.

## 5. Day 2 Summary

**Activity:** Jupyter Notebook Setup and Basic Data Analysis (`Day-02/`)

Configured the project `.venv`, installed Jupyter Notebook 7.7.0 and IPython Kernel, verified the notebook used the `.venv` Python interpreter, and performed basic analysis on a five-student dataset inside `01_python_data_science_basics.ipynb`:

- **Dataset:** Arun (85, B), Bala (72, C), Kavin (91, A), Ravi (68, C), Vijay (95, A).
- **Computed Statistics:** Total = `411`, Average = `82.2`, Highest = `95`, Lowest = `68`.
- **Students Above Average:** Arun, Kavin, and Vijay.
- `baseline_report.md` — Day 2 documentation covering setup, exercises, dataset results, learning outcomes, and GitHub status.
- Added `.gitignore` to exclude `.venv/`, `venv/`, `__pycache__/`, `*.py[cod]`, `.ipynb_checkpoints/`, `.vscode/`, and `.env`, and removed the tracked checkpoint file.
- Evidence saved in `Evidences/`: `Day-02-Above-Average-Analysis.png`, `Day-02-Dataset-Statistics.png`, `Day-02-Python-Environment.png`, `Day-02-Student-Grading.png`.

## 6. Day 3 Summary

**Activity:** Variables, Data Types and Input/Output (`Day-03/`)

Implemented and tested three standalone Python scripts focused on variables, core types, user input, type conversion, formatted output, and error handling:

- `01_variables_datatypes.py` — Demonstrates `str`, `int`, `float`, and `bool` variables and verifies each type with `type()`.
- `02_student_details.py` — Collects student name, age, department, college name, and CGPA; validates numeric conversion and basic value ranges; outputs a formatted student profile.
- `03_simple_calculator.py` — Performs addition, subtraction, multiplication, division, and modulus on two numbers while safely handling division/modulus by zero and invalid numeric input.
- `baseline_report.md` — Full Day 3 report with verified execution outputs.

All three scripts were executed with `.venv\Scripts\python.exe` and verified across normal, boundary, and invalid inputs.

## 7. Day 4 Summary

**Activity:** Five Conditional and Loop Exercises (`Day-04/`)

Implemented five commented, beginner-friendly scripts using `if`/`elif`/`else` statements and `for` loops, each with input validation:

- `01_even_odd.py` — Verified with `8`, `7`, `0`, `-4`, `-9`, and `abc`.
- `02_largest_number.py` — Verified with `12, 45, 23`, `50, 10, 20`, `5, 9, 30`, `-5, -2, -10`, `7, 7, 7`, `15, 15, 10`, and `3.14, 3.1415, 2.71`.
- `03_multiplication_table.py` — Verified with `5`, `0`, and `-3`.
- `04_factorial.py` — Verified with `5`, `0`, `1`, `10`, `-4`, and `xyz`.
- `05_prime_number.py` — Verified with `7`, `12`, `2`, `1`, `0`, `-5`, `29`, and `49`.
- `baseline_report.md` — Full Day 4 report detailing testing and verified results.

Every test case produced the expected result.

## 8. GitHub Repository Information

- **Repository URL:** `https://github.com/jonekavish-dot/OPEN-HIRING_Fractal-Data-Science`
- **Remote Name:** `origin` (`https://github.com/jonekavish-dot/OPEN-HIRING_Fractal-Data-Science.git`)
- **Primary Branch:** `main` (tracking `origin/main`)
- **Repository Validation Checks:**
  - Local Git repository initialized: **Pass**
  - Remote `origin` matches expected GitHub URL: **Pass**
  - Branch `main` exists and tracks `origin/main`: **Pass**
  - Existing `Day-01/` and `Day-02/` folders preserved untouched: **Pass**
  - `Day-03/` and `Day-04/` contain all expected Python scripts and `baseline_report.md`: **Pass**
  - `.gitignore` excludes `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`, and `.env`: **Pass**
  - No `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`, or `.env` files tracked in Git: **Pass**

### Existing Commits Prior to Week 1 Days 3–5 Commit

- `ea1ed57` — Update Day 2 report and add Git ignore rules
- `62a32a5` — Complete Week 1 Day 2 Jupyter data analysis exercises
- `e0a0ae8` — Update baseline report with Git and GitHub setup
- `df72c5d` — Renamed Evidence Pictures
- `3ab6ad2` — Complete Week 1 Day 1 Python baseline exercises

## 9. Tools and Technologies Used

- Python 3.14.3
- Jupyter Notebook 7.7.0 & IPython Kernel 7.4.0
- Visual Studio Code
- Python virtual environment (`.venv`)
- Windows 11 & PowerShell
- Git and GitHub
- Markdown

## 10. Skills Acquired

- Writing, executing, and structuring modular Python scripts.
- Working with core Python data types (`str`, `int`, `float`, `bool`) and verifying them with `type()`.
- Interactive input handling, type conversion (`int()`, `float()`), and formatted f-string output.
- Defensive programming using `try`/`except ValueError` and zero-division guards.
- Conditional logic (`if`, `elif`, `else`) and iteration (`for`, `range()`, `break`).
- Basic dataset analysis with Python lists and built-in functions (`sum()`, `len()`, `min()`, `max()`).
- Setting up isolated `.venv` environments and running Jupyter notebooks.
- Using Git and GitHub with proper `.gitignore` hygiene.

## 11. Challenges Faced

- Keeping repository tracking clean after Jupyter created `.ipynb_checkpoints/` (resolved on Day 2 by adding `.gitignore` rules and removing the checkpoint from Git tracking).
- Ensuring safe handling of edge cases across Day 3 and Day 4 exercises, including division/modulus by zero, negative factorials, numbers less than 2 in primality checks, square-number composites such as `49`, tied values in comparisons, and non-numeric input.
- Preserving consistency across daily folders and documentation reports while keeping existing Day 1 and Day 2 work intact.

## 12. Overall Baseline Assessment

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
| Data handling with Pandas and NumPy | Planned for Week 2 |
| Data cleaning & preprocessing | Planned for Week 2 |
| Data visualization (Matplotlib / Seaborn) | Planned for Week 2+ |

### Remaining Manual Evidence Screenshots (Days 3–5)

Genuine screenshots for Days 3–5 should be captured manually and placed in `Evidences/`:

- **Day 3:** `01_variables_datatypes.py` output, `02_student_details.py` input/output, `03_simple_calculator.py` normal and divide-by-zero output.
- **Day 4:** Outputs for `01_even_odd.py`, `02_largest_number.py`, `03_multiplication_table.py`, `04_factorial.py`, and `05_prime_number.py` (including edge cases).
- **Day 5:** GitHub repository view showing all Week 1 folders/files, terminal showing `git commit` / `git push` output, and rendered `Week-01-Baseline-Report.md`.

## 13. Week 2 Learning Plan

- Strengthen Python fundamentals with functions, dictionaries, tuples, sets, and file handling (`csv`/`json`).
- Learn and practise **NumPy** for numerical arrays and vectorized operations.
- Learn and practise **Pandas** for loading, inspecting, filtering, grouping, and cleaning tabular datasets.
- Explore basic data visualization using **Matplotlib** (and introductory **Seaborn**).
- Work toward preparing a cleaned dataset with documented preprocessing steps and a clear repository README.
- Continue committing clean, verified code, reports, and genuine evidence screenshots to GitHub.
