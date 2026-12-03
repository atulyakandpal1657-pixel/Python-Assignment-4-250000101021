# Write a program to import the math module and calculate the square root and factorial of a number.

import math
n = float(input("Enter a non-negative number: "))
if n < 0: 
    print("Invalid negative input.")
else:
    print("Square root =", math.sqrt(n))
    if n.is_integer(): 
        print("Factorial =", math.factorial(int(n)))
    else: 
        print("Factorial requires an integer.")

