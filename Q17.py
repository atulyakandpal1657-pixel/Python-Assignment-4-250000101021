# Write a function to calculate the factorial of a number.

def factorial(n):
    if n < 0: 
        return None
    result = 1
    for i in range(1, n+1): 
        result *= i
    return result

n = int(input("Enter number: "))
if n < 0:
    print("Invalid input")
else:
    print("Factorial =", factorial(n))

