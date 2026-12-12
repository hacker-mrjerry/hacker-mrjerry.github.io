# Program 45: Password length exception
try:
    pwd = input("Enter password: ")
    if not (6 <= len(pwd) <= 16):
        raise ValueError("Password length must be 6 to 16 characters")
    print("Password accepted")
except ValueError as e:
    print("Error:", e)
