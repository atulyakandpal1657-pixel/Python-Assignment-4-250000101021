# Write a function to count vowels in a given string.

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count

text = input("Enter string: ")
print("Vowels =", count_vowels(text))

