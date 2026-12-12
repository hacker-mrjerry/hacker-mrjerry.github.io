# Question Bank Q 11: Employee bonus based on years of service
salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))
if years < 3:
    bonus = 0
elif years <= 5:
    bonus = salary * 0.05
else:
    bonus = salary * 0.10
print("Bonus:", bonus)
print("Total salary:", salary + bonus)
