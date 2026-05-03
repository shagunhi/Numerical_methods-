# Bisection Method - Find root of equation f(x) = x^3 - 4x - 9
# Equation: f(x) = x^3 - 4x - 9 = 0

def f(x):
    return x**3 - 4*x - 9

# Initial values
a = 2.0
b = 3.0
tolerance = 0.0001
max_iterations = 100

print("Bisection Method")
print("=" * 60)
print("Find root of: f(x) = x^3 - 4x - 9 = 0")
print("Initial guesses: a =", a, ", b =", b)
print("Tolerance =", tolerance)
print("=" * 60)
print()

# Print header for iteration table
print(f"{'Iteration':<12} {'a':<12} {'b':<12} {'c':<12} {'f(c)':<12} {'Error':<12}")
print("-" * 72)

root = 0
error = 1
iteration = 0

# Bisection method loop
while error > tolerance and iteration < max_iterations:
    c = (a + b) / 2.0  # Mid point
    fc = f(c)
    
    # Store previous value for error calculation
    if iteration == 0:
        root = c
    else:
        error = abs(c - root)
    
    root = c
    
    # Print iteration details
    print(f"{iteration+1:<12} {a:<12.6f} {b:<12.6f} {c:<12.6f} {fc:<12.6f} {error:<12.6f}")
    
    # Decide next interval
    if f(a) * fc < 0:
        b = c
    else:
        a = c
    
    iteration = iteration + 1

print("-" * 72)
print()
print("Result:")
print("Root =", round(root, 6))
print("f(root) =", round(f(root), 8))
print("Number of iterations =", iteration)
