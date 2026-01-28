import math

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

discriminant = b**2 - 4*a*c

if discriminant > 0:
    root1 = (-b + math.sqrt(discriminant)) / (2*a)
    root2 = (-b - math.sqrt(discriminant)) / (2*a)
    print(f"Real and Distinct Roots: {root1} and {root2}")
elif discriminant == 0:
    root = -b / (2*a)
    print(f"Real and Equal Roots: {root}")
else:
    real_part = -b / (2*a)
    imag_part = math.sqrt(-discriminant) / (2*a)
    print(f"Imaginary Roots: {real_part} + {imag_part}j and {real_part} - {imag_part}j")