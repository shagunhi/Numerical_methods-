# Newton-Raphson Method - Find root using tangent line approach
# Equation: f(x) = x^3 - 4x - 9 = 0
# Derivative: f'(x) = 3x^2 - 4

def f(x):
    return x**3 - 4*x - 9

def df(x):
    return 3*x**2 - 4

# Initial value
x0 = 2.5
tolerance = 0.0001
max_iterations = 100

print("Newton-Raphson Method")
print("=" * 70)
print("Find root of: f(x) = x^3 - 4x - 9 = 0")
print("Derivative: f'(x) = 3x^2 - 4")
print("Initial guess: x0 =", x0)
print("Tolerance =", tolerance)
print("=" * 70)
print()

# Print header for iteration table
print(f"{'Iter':<6} {'x':<15} {'f(x)':<15} {'f\'(x)':<15} {'Error':<15}")
print("-" * 70)

x = x0
error = 1
iteration = 0

# Newton-Raphson method loop
while error > tolerance and iteration < max_iterations:
    fx = f(x)
    dfx = df(x)
    
    # Calculate new x using Newton-Raphson formula
    x_new = x - (fx / dfx)
    
    # Calculate error
    error = abs(x_new - x)
    
    # Print iteration details
    print(f"{iteration+1:<6} {x:<15.6f} {fx:<15.6f} {dfx:<15.6f} {error:<15.6f}")
    
    x = x_new
    iteration = iteration + 1

print("-" * 70)
print()
print("Result:")
print("Root =", round(x, 6))
print("f(root) =", round(f(x), 8))
print("Number of iterations =", iteration)
