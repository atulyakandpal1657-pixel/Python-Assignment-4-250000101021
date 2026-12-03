# Write a function to find the length of a string without using the len() function.

def string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count

text = input("Enter string: ")
print("Length =", string_length(text))

