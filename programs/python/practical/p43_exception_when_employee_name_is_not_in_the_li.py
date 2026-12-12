# Program 43: Exception when employee name is not in the list
employees = ["Ravi", "Priya", "Amit"]

name = input("Enter employee name: ")
try:
    if name not in employees:
        raise ValueError(name + " is not in the employee list")
    print("Employee found:", name)
except ValueError as e:
    print("Error:", e)
