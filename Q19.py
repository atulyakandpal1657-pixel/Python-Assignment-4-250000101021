# Write a function to check whether a string is a palindrome.

def is_palindrome(text):
    text = text.replace(" ", "").lower()
    return text == text[::-1]

word = input("Enter string: ")
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not palindrome")

