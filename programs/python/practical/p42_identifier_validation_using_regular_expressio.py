# Program 42: Identifier validation using Regular Expressions
import re

pattern = r"[a-k][0369][A-Za-z0-9#]*"
text = input("Enter identifier: ")

if re.fullmatch(pattern, text):
    print("Valid identifier")
else:
    print("Invalid identifier")
