# Write a function that accepts a list as an argument and returns its largest element.

def largest(values):
    if not values: 
        raise ValueError("List must not be empty")
    return max(values)

print("Largest =", largest([5, 9, 2, 14, 7]))

