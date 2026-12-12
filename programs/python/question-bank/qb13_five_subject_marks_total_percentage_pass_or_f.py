# Question Bank Q 13: Five subject marks: total, percentage, pass or fail
marks = []
for i in range(5):
    marks.append(float(input(f"Marks of subject {i + 1}: ")))
total = sum(marks)
percentage = total / 5
if all(m >= 40 for m in marks):
    print("PASS")
else:
    print("FAIL")
print("Total:", total)
print("Percentage:", percentage)
