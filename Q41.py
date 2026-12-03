# Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.

module_code = "def square(n):\n    return n * n\n"
with open("square_module.py", "w", encoding="utf-8") as file:
    file.write(module_code)

import square_module
print("Square =", square_module.square(5))