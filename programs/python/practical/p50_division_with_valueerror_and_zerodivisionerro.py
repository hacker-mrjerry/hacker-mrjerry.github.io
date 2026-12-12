# Program 50: Division with ValueError and ZeroDivisionError handling
try:
    a = int(input("First number: "))
    b = int(input("Second number: "))
    print("Result:", a / b)
except ValueError:
    print("Please enter numbers only")
except ZeroDivisionError:
    print("You cannot divide by zero")
