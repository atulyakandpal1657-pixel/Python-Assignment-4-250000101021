# Write a program to modify a global variable inside a function using the global keyword.

count = 10
def update():
    global count
    count = 20
    
update()
print("Updated global count =", count)

