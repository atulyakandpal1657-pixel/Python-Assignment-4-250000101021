# Write a program to demonstrate the use of ceil(), floor() and sqrt() functions.

import math
n = float(input("Enter a positive number: "))
if n < 0: 
    print("Square root is not real.")
else:
    print("Ceil =", math.ceil(n))
    print("Floor =", math.floor(n))
    print("Square root =", math.sqrt(n))

