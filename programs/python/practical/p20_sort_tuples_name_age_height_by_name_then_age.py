# Program 20: Sort tuples (name, age, height) by name, then age, then height
n = int(input("How many people? "))
people = []
for i in range(n):
    name = input("Name: ")
    age = int(input("Age: "))
    height = float(input("Height (in cm): "))
    people.append((name, age, height))
people.sort()
print("Sorted list:", people)
