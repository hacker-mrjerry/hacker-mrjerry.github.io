# Program 48: User-defined exception NotEligibleForDrivingLicense
class NotEligibleForDrivingLicense(Exception):
    pass

try:
    age = int(input("Enter age: "))
    if age < 18:
        raise NotEligibleForDrivingLicense("Age must be 18 or more")
    print("Eligible for driving license")
except NotEligibleForDrivingLicense as e:
    print("Error:", e)
