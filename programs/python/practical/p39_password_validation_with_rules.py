# Program 39: Password validation with rules
password = input("Enter password: ")

has_lower = any(c.islower() for c in password)
has_upper = any(c.isupper() for c in password)
has_digit = any(c.isdigit() for c in password)
has_special = any(c in "$#@" for c in password)
good_length = 6 <= len(password) <= 16

if has_lower and has_upper and has_digit and has_special and good_length:
    print("Password is VALID")
else:
    print("Password is INVALID")
