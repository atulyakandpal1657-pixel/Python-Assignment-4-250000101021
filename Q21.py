# Write a function to calculate the sum of digits of a number.

def digit_sum(n):
    n = abs(n)
    total = 0
    while n:
        total += n % 10
        n //= 10
    return total

number = int(input("Enter number: "))
print("Sum of digits =", digit_sum(number))

