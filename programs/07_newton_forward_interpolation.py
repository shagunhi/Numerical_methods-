# Newton Forward Interpolation Method
# Tabular data with equally spaced x values
# Find y at given x

print("Newton Forward Interpolation Method")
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
x_point = 2.5

print("Find y at x =", x_point)
print()

# Calculate forward difference table
n = len(x_values)

# Create difference table
delta = []
for i in range(n):
    delta.append([0] * n)

# Initialize first column with y values
for i in range(n):
    delta[i][0] = y_values[i]

# Calculate differences
for j in range(1, n):
    for i in range(n - j):
        delta[i][j] = delta[i+1][j-1] - delta[i][j-1]

# Print difference table
print("Forward Difference Table:")
print("-" * 70)
for i in range(n):
    row_str = f"x = {x_values[i]:.1f}: y = {delta[i][0]:.4f}"
    for j in range(1, n - i):
        row_str += f" | Δ^{j}y = {delta[i][j]:.4f}"
    print(row_str)
print()

# Newman Forward Interpolation formula
# p = (x - x0) / h
p = (x_point - x_values[0]) / h

print("p = (x - x0) / h = ({} - {}) / {} = {}".format(x_point, x_values[0], h, p))
print()

# Result using Newton forward formula
y_result = delta[0][0]

print("Interpolation calculation:")
print(f"y = {delta[0][0]}", end="")

# Calculate binomial coefficients and use differences
for k in range(1, n):
    # Calculate binomial coefficient C(p, k)
    binom_coeff = 1
    for i in range(k):
        binom_coeff = binom_coeff * (p - i) / (i + 1)
    
    term = binom_coeff * delta[0][k]
    y_result = y_result + term
    
    print(f" + C({p}, {k}) * {delta[0][k]}", end="")

print()
print()
print("=" * 70)
print("Result:")
print(f"Interpolated value at x = {x_point} is y = {round(y_result, 6)}")
print("=" * 70)
