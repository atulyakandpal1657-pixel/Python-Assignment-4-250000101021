# Write a program to calculate the factorial of a number using the math module.

import math
n = int(input("Enter a non-negative integer: "))
if n < 0: 
    print("Factorial is not defined for negative integers.")
else: 
    print("Factorial =", math.factorial(n))

