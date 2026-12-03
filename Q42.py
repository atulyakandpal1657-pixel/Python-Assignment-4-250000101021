# Write a program to create a module containing functions for addition, subtraction, multiplication and division.

module_code = """def add(a, b): return a+b
def subtract(a, b): return a-b
def multiply(a, b): return a*b
def divide(a, b):
    if b == 0: raise ZeroDivisionError("Cannot divide by zero")
    return a/b
"""
with open("calculator_module.py", "w", encoding="utf-8") as file:
    file.write(module_code)
import calculator_module as calc
print(calc.add(8, 4), calc.subtract(8, 4), calc.multiply(8, 4), calc.divide(8, 4))

