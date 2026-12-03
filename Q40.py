# Write a program to demonstrate how local variables behave when two different functions use variables with the same name.

def first():
    value = 10
    print("First function:", value)

def second():
    value = 20
    print("Second function:", value)
    
first()
second()

