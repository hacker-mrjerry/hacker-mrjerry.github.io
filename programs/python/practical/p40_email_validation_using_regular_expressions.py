# Program 40: Email validation using Regular Expressions
import re

pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
email = input("Enter email: ")

if re.fullmatch(pattern, email):
    print("Valid email")
else:
    print("Invalid email")
