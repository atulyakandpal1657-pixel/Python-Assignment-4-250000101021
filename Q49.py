# Write a program to create a user-defined module for student marks calculation and use it in another Python program.

module_code = """def calculate(marks):
    total = sum(marks)
    average = total / len(marks) if marks else 0
    return total, average
"""
with open("marks_module.py", "w", encoding="utf-8") as file:
    file.write(module_code)
import marks_module
total, average = marks_module.calculate([80, 85, 90, 75, 95])
print("Total =", total, "Average =", average)

