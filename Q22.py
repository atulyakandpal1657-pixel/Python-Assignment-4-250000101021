# Write a function to find the largest element in a list.

def largest(values):
    if not values: 
        raise ValueError("List must not be empty")
    return max(values)

numbers = [12, 45, 7, 89, 23]
print("Largest element:", largest(numbers))

