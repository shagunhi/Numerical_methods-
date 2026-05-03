# Numerical Methods - Python Programs for B.Tech Exams

This directory contains 8 simple Python programs implementing fundamental Numerical Methods. These programs are designed to be beginner-friendly and suitable for B.Tech practical exams and viva preparation.

## Programs Included

### 1. **Bisection Method** (`01_bisection_method.py`)
- **Purpose**: Finds the root of an equation using interval bisection
- **Equation**: f(x) = x³ - 4x - 9 = 0
- **Method**: Repeatedly divides the interval in half until convergence
- **Run**: `python 01_bisection_method.py`
- **Output**: Shows iteration table with approximations and errors

### 2. **Regula Falsi Method** (`02_regula_falsi_method.py`)
- **Purpose**: Finds the root using false position method
- **Equation**: f(x) = x³ - 4x - 9 = 0
- **Method**: Uses linear interpolation to find next approximation
- **Run**: `python 02_regula_falsi_method.py`
- **Output**: Shows iteration table with root approximations

### 3. **Newton-Raphson Method** (`03_newton_raphson_method.py`)
- **Purpose**: Finds the root using tangent line approach
- **Equation**: f(x) = x³ - 4x - 9 = 0
- **Derivative**: f'(x) = 3x² - 4
- **Run**: `python 03_newton_raphson_method.py`
- **Output**: Shows iteration table with rapid convergence

### 4. **Gauss Elimination Method** (`04_gauss_elimination_method.py`)
- **Purpose**: Solves system of linear equations
- **System**: 
  - 2x + y + z = 5
  - 3x + 5y + 2z = 15
  - x + 2y + 4z = 8
- **Method**: Forward elimination followed by back substitution
- **Run**: `python 04_gauss_elimination_method.py`
- **Output**: Shows matrix transformations and final solution

### 5. **Jacobi Iteration Method** (`05_jacobi_iteration_method.py`)
- **Purpose**: Solves system of linear equations iteratively
- **System**:
  - 10x - y + 2z = 6
  - -x + 11y - z = 25
  - 2x - y + 10z = -11
- **Method**: Uses Jacobi formula with previous iteration values
- **Run**: `python 05_jacobi_iteration_method.py`
- **Output**: Shows convergence iterations

### 6. **Gauss-Seidel Method** (`06_gauss_seidel_method.py`)
- **Purpose**: Solves system of linear equations iteratively (faster than Jacobi)
- **System**: Same as Jacobi method
- **Method**: Uses latest calculated values immediately in iteration
- **Run**: `python 06_gauss_seidel_method.py`
- **Output**: Shows faster convergence than Jacobi

### 7. **Newton Forward Interpolation** (`07_newton_forward_interpolation.py`)
- **Purpose**: Finds value at intermediate point using forward differences
- **Data**: x = [1, 2, 3, 4, 5], y = [1, 8, 27, 64, 125]
- **Interpolation Point**: x = 2.5
- **Method**: Creates difference table, uses Newton forward formula
- **Run**: `python 07_newton_forward_interpolation.py`
- **Output**: Shows difference table and interpolated value

### 8. **Newton Backward Interpolation** (`08_newton_backward_interpolation.py`)
- **Purpose**: Finds value at intermediate point using backward differences
- **Data**: x = [1, 2, 3, 4, 5], y = [1, 8, 27, 64, 125]
- **Interpolation Point**: x = 4.5
- **Method**: Creates difference table, uses Newton backward formula
- **Run**: `python 08_newton_backward_interpolation.py`
- **Output**: Shows difference table and interpolated value

## Requirements

- Python 3.x
- No external libraries required (uses only built-in Python)

## How to Run

Open terminal and navigate to this directory, then run any program:

```bash
python 01_bisection_method.py
python 02_regula_falsi_method.py
python 03_newton_raphson_method.py
python 04_gauss_elimination_method.py
python 05_jacobi_iteration_method.py
python 06_gauss_seidel_method.py
python 07_newton_forward_interpolation.py
python 08_newton_backward_interpolation.py
```

## Key Features of These Programs

✓ **Simple and Beginner-Friendly**: Uses only basic Python syntax
✓ **No External Libraries**: Only built-in Python functions
✓ **No User Input**: All values predefined in code
✓ **Iteration-wise Output**: Shows calculations at each step
✓ **Educational Comments**: Explains important steps
✓ **Formatted Tables**: Clear display of results
✓ **Exam-Ready**: Suitable for B.Tech practical lab work
✓ **Easy to Modify**: Simple to change parameters and equations

## How to Use in Exams

1. **For Practical Lab Work**: Copy any program and run directly
2. **For Viva Preparation**: Study the code structure and understand:
   - How each method converges
   - Why iteration stops (tolerance vs error)
   - How to modify initial guesses/equations
3. **To Adapt Programs**: 
   - Change the equation in f(x) functions
   - Modify initial guesses and tolerance values
   - Change the coefficient matrix for linear systems
   - Update tabular data for interpolation

## Sample Output

When you run a program, you'll see:
- Clear title with method name and equation
- Parameter values (initial guesses, tolerance, etc.)
- Iteration table with step-by-step calculations
- Error values to show convergence
- Final result clearly displayed

## Important Notes

- All programs use fixed decimal values (e.g., 2.0, 3.0)
- Tolerance = 0.0001 by default (adjust as needed)
- Programs stop when either tolerance is reached or max iterations exceeded
- Numbers displayed with suitable decimal places
- Programs are self-contained with no dependencies

## For B.Tech Viva

Students should be able to explain:
1. What problem each method solves
2. How the iteration works step-by-step
3. Why each method converges or diverges
4. How to modify the code for different problems
5. Advantages and disadvantages of each method
6. When to use which method

---

**Created**: 2024
**Purpose**: B.Tech Numerical Methods Practical Lab Programs
**Level**: Beginner-Friendly for University Students
