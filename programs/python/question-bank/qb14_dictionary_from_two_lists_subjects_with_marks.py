# Question Bank Q 14: Dictionary from two lists, subjects with marks above 70
subjects = ["Maths", "Python", "English", "DSA", "Biology"]
marks = [78, 65, 85, 72, 55]
result = dict(zip(subjects, marks))
for sub, m in result.items():
    if m > 70:
        print(sub, m)
