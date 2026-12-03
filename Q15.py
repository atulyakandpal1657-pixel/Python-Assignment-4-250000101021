# Write a function to check whether a number is even or odd.

def even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

number = int(input("Enter an integer: "))
result = even_odd(number)

