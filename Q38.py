# Write a program to demonstrate the difference between local and global variables having the same name.

value = "Global value"
def show():
    value = "Local value"
    print("Inside function:", value)
    
show()
print("Outside function:", value)

