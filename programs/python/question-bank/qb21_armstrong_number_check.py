# Question Bank Q 21: Armstrong number check
n = int(input("Enter a number: "))
digits = str(n)
power = len(digits)
total = 0
for d in digits:
    total += int(d) ** power
if total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
