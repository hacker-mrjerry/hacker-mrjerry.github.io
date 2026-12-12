# Program 1: GCD of two numbers (no built-in function)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
x, y = a, b
while y != 0:
    x, y = y, x % y
print("GCD is", x)
