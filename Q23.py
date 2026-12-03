# Write a function to calculate the average of a list of numbers.

def average(values):
    if not values: 
        raise ValueError("List must not be empty")
    return sum(values) / len(values)

numbers = [10, 20, 30, 40]
print("Average =", average(numbers))

