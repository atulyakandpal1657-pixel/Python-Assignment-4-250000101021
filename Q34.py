# Write a function that accepts a string and returns the number of uppercase and lowercase characters.

def count_case(text):
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower

print("Uppercase, lowercase =", count_case("PyTHon"))

