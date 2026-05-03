# Regula Falsi Method - Find root using False Position method
# Equation: f(x) = x^3 - 4x - 9 = 0

def f(x):
    return x**3 - 4*x - 9

# Initial values
a = 2.0
b = 3.0
tolerance = 0.0001
max_iterations = 100

print("Regula Falsi Method (False Position Method)")
print("=" * 70)
print("Find root of: f(x) = x^3 - 4x - 9 = 0")
print("Initial guesses: a =", a, ", b =", b)
print("Tolerance =", tolerance)
print("=" * 70)
print()

# Print header for iteration table
print(f"{'Iter':<6} {'a':<12} {'b':<12} {'c':<12} {'f(c)':<12} {'Error':<12}")
print("-" * 70)

root = 0
error = 1
iteration = 0

# Regula Falsi method loop
while error > tolerance and iteration < max_iterations:
    fa = f(a)
    fb = f(b)
    
    # Calculate false position
    c = a - (fa * (b - a)) / (fb - fa)
    fc = f(c)
    
    # Calculate error
    if iteration == 0:
        root = c
    else:
        error = abs(c - root)
    
    root = c
    
    # Print iteration details
    print(f"{iteration+1:<6} {a:<12.6f} {b:<12.6f} {c:<12.6f} {fc:<12.6f} {error:<12.6f}")
    
    # Decide next interval
    if fa * fc < 0:
        b = c
    else:
        a = c
    
    iteration = iteration + 1

print("-" * 70)
print()
print("Result:")
print("Root =", round(root, 6))
print("f(root) =", round(f(root), 8))
print("Number of iterations =", iteration)
