# Write a function to find the square and cube of a given number.

def square_cube(n):
    return n**2, n**3

number = float(input("Enter number: "))
square, cube = square_cube(number)
print("Square =", square, "Cube =", cube)

