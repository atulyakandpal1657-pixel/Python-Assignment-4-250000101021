# Write a program to calculate the GCD and LCM of two numbers using mathematical functions.

import math
a, b = map(int, input("Enter two integers: ").split())
gcd = math.gcd(a, b)
lcm = abs(a*b) // gcd if gcd else 0
print("GCD =", gcd, "LCM =", lcm)

