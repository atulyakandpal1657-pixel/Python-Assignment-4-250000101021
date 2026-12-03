# Write a program to calculate the square root of a number using the math module.

import math
n = float(input("Enter a non-negative number: "))
if n < 0: 
    print("Square root is not real for a negative number.")
else: 
    print("Square root =", math.sqrt(n))

