# Program 24: Accept name, age, marks and check loan eligibility
name = input("Name: ")
age = int(input("Age: "))
marks = float(input("Academic marks (%): "))
if 17 <= age <= 21 and marks >= 80:
    print(name, "is ELIGIBLE for the loan")
else:
    print(name, "is NOT eligible for the loan")
