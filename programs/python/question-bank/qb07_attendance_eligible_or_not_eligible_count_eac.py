# Question Bank Q 7: Attendance: Eligible or Not Eligible, count each
attendance = [80, 65, 75, 90, 50]
eligible = 0
not_eligible = 0
for a in attendance:
    if a >= 75:
        print(a, "Eligible")
        eligible += 1
    else:
        print(a, "Not Eligible")
        not_eligible += 1
print("Eligible count:", eligible)
print("Not eligible count:", not_eligible)
