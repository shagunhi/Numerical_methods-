# Gauss Elimination Method - Solve system of linear equations
# System:
# 2x + y + z = 5
# 3x + 5y + 2z = 15
# x + 2y + 4z = 8

print("Gauss Elimination Method")
print("=" * 70)
print("Solve the system of equations:")
print("2x + y + z = 5")
print("3x + 5y + 2z = 15")
print("x + 2y + 4z = 8")
print("=" * 70)
print()

# Create augmented matrix [A|b]
matrix = [
    [2.0, 1.0, 1.0, 5.0],
    [3.0, 5.0, 2.0, 15.0],
    [1.0, 2.0, 4.0, 8.0]
]

n = 3

print("Original Augmented Matrix:")
for i in range(n):
    print(matrix[i])
print()

# Forward elimination (Gauss Elimination)
print("Forward Elimination:")
print("-" * 70)

for i in range(n):
    # Find pivot
    max_row = i
    for k in range(i + 1, n):
        if abs(matrix[k][i]) > abs(matrix[max_row][i]):
            max_row = k
    
    # Swap rows if needed
    matrix[i], matrix[max_row] = matrix[max_row], matrix[i]
    
    # Make all rows below this one 0 in current column
    for k in range(i + 1, n):
        if matrix[i][i] != 0:
            factor = matrix[k][i] / matrix[i][i]
            for j in range(i, n + 1):
                matrix[k][j] = matrix[k][j] - factor * matrix[i][j]

print("Matrix After Forward Elimination (Upper Triangular Form):")
for i in range(n):
    print(matrix[i])
print()

# Back substitution
print("Back Substitution:")
print("-" * 70)

solution = [0] * n

for i in range(n - 1, -1, -1):
    solution[i] = matrix[i][n]
    for j in range(i + 1, n):
        solution[i] = solution[i] - matrix[i][j] * solution[j]
    solution[i] = solution[i] / matrix[i][i]

print()
print("Solution:")
print("x =", round(solution[0], 6))
print("y =", round(solution[1], 6))
print("z =", round(solution[2], 6))
