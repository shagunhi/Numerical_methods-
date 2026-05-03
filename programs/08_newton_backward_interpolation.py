# Newton Backward Interpolation Method
# Tabular data with equally spaced x values
# Find y at given x using backward differences

print("Newton Backward Interpolation Method")
print("=" * 70)
print("Tabular Data (equally spaced)")
print("=" * 70)

# Predefined tabular data
x_values = [1.0, 2.0, 3.0, 4.0, 5.0]
y_values = [1.0, 8.0, 27.0, 64.0, 125.0]

print("\nx values:", x_values)
print("y values:", y_values)
print()

# Step size
h = x_values[1] - x_values[0]
print("Step size h =", h)

# Point to interpolate
x_point = 4.5

print("Find y at x =", x_point)
print()

# Calculate backward difference table
n = len(x_values)

# Create difference table
delta = []
for i in range(n):
    delta.append([0] * n)

# Initialize first column with y values
for i in range(n):
    delta[i][0] = y_values[i]

# Calculate differences (same as forward, but we'll use from the bottom)
for j in range(1, n):
    for i in range(n - j):
        delta[i][j] = delta[i+1][j-1] - delta[i][j-1]

# Print difference table
print("Backward Difference Table:")
print("-" * 70)
for i in range(n):
    row_str = f"x = {x_values[i]:.1f}: y = {delta[i][0]:.4f}"
    for j in range(1, n - i):
        row_str += f" | ∇^{j}y = {delta[i][j]:.4f}"
    print(row_str)
print()

# Newton Backward Interpolation formula
# p = (x - xn) / h  where xn is last x value
p = (x_point - x_values[n-1]) / h

print("p = (x - xn) / h = ({} - {}) / {} = {}".format(x_point, x_values[n-1], h, p))
print()

# Result using Newton backward formula
# Start from last y value
y_result = delta[n-1][0]

print("Interpolation calculation:")
print(f"y = {delta[n-1][0]}", end="")

# Calculate using backward differences
for k in range(1, n):
    # Calculate binomial coefficient C(p, k)
    binom_coeff = 1
    for i in range(k):
        binom_coeff = binom_coeff * (p + i) / (i + 1)
    
    term = binom_coeff * delta[n-1][k]
    y_result = y_result + term
    
    print(f" + C({p}, {k}) * {delta[n-1][k]}", end="")

print()
print()
print("=" * 70)
print("Result:")
print(f"Interpolated value at x = {x_point} is y = {round(y_result, 6)}")
print("=" * 70)
