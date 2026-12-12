# Question Bank Q 26: Five marks in a list: total, percentage and grade
marks = []
for i in range(5):
    marks.append(int(input("Marks of subject " + str(i + 1) + ": ")))
total = sum(marks)
percentage = total / 5
if percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "F"
print("Total:", total)
print("Percentage:", percentage)
print("Grade:", grade)
