# Question Bank Q 30: Employee with highest salary using a dictionary
n = int(input("How many employees? "))
employees = {}
for i in range(n):
    name = input("Employee name: ")
    salary = float(input("Salary: "))
    employees[name] = salary
top = max(employees, key=employees.get)
print("Highest salary:", top, employees[top])
