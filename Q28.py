# Write a function to calculate simple interest using arguments and a return statement.

def simple_interest(p, r, t):
    return p * r * t / 100

principal = 1000
rate = 5
time = 2
print("Simple interest =", simple_interest(principal, rate, time))

