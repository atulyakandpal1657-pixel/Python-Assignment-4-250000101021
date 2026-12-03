# Write a program to create a simple user-defined package containing two modules and import functions from both modules.

import os
os.makedirs("student_package", exist_ok=True)
with open("student_package/__init__.py", "w", encoding="utf-8") as f: 
    f.write("")
with open("student_package/arithmetic.py", "w", encoding="utf-8") as f:
    f.write("def add(a, b): return a + b\n")
with open("student_package/greeting.py", "w", encoding="utf-8") as f:
    f.write('def greet(name): return "Hello, " + name\n')
from student_package.arithmetic import add
from student_package.greeting import greet
print("Sum =", add(5, 7))
print(greet("Ray"))

