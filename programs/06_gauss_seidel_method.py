# Gauss-Seidel Method - Solve system iteratively (faster convergence than Jacobi)
# System:
# 10x - y + 2z = 6
# -x + 11y - z = 25
# 2x - y + 10z = -11

print("Gauss-Seidel Method")
print("=" * 70)
print("Solve the system of equations:")
print("10x - y + 2z = 6")
print("-x + 11y - z = 25")
print("2x - y + 10z = -11")
print("=" * 70)
print()

# In Gauss-Seidel, we use the latest calculated values immediately
# 10x - y + 2z = 6  =>  x = (6 + y - 2z) / 10
# -x + 11y - z = 25 =>  y = (25 + x + z) / 11
# 2x - y + 10z = -11 =>  z = (-11 - 2x + y) / 10

tolerance = 0.0001
max_iterations = 100

# Initial approximations
x = 0.0
y = 0.0
z = 0.0

print("Initial approximation: x =", x, ", y =", y, ", z =", z)
print()

# Print header for iteration table
print(f"{'Iter':<6} {'x':<15} {'y':<15} {'z':<15} {'Error':<15}")
print("-" * 70)

iteration = 0

# Gauss-Seidel iteration
while iteration < max_iterations:
    # Store previous values
    x_old = x
    y_old = y
    z_old = z
    
    # Calculate new values using latest values (Gauss-Seidel)
    x = (6.0 + y_old - 2*z_old) / 10.0
    y = (25.0 + x - z_old) / 11.0  # Using new x value
    z = (-11.0 - 2*x + y) / 10.0   # Using new x and y values
    
    # Calculate error
    error = abs(x - x_old) + abs(y - y_old) + abs(z - z_old)
    
    # Print iteration details
    print(f"{iteration+1:<6} {x:<15.6f} {y:<15.6f} {z:<15.6f} {error:<15.6f}")
    
    iteration = iteration + 1
    
    # Check for convergence
    if error < tolerance:
        break

print("-" * 70)
print()
print("Solution:")
print("x =", round(x, 6))
print("y =", round(y, 6))
print("z =", round(z, 6))
print("Number of iterations =", iteration)
