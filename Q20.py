# Write a function to reverse a given string.

def reverse_string(text):
    result = ""
    for ch in text: 
        result = ch + result
    return result

word = input("Enter string: ")
print("Reversed string:", reverse_string(word))

