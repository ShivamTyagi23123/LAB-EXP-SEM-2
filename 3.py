import math
a, b, c = 5, 6, 7
s = (a + b + c)/2 # Semi-perimeter
area = math.sqrt(s * (s - a) * (s - b) * (s - c))
print("Area of the Triangle:", area)