# Write a function to calculate the area of a circle.

import math
def area_circle(radius):
    return math.pi * radius ** 2

r = float(input("Enter radius: "))
print("Area =", area_circle(r))

