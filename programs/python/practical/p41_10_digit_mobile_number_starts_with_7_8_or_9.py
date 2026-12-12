# Program 41: 10-digit mobile number (starts with 7, 8 or 9)
import re

number = input("Enter mobile number: ")

if re.fullmatch(r"[789][0-9]{9}", number):
    print("Valid mobile number")
else:
    print("Invalid mobile number")
