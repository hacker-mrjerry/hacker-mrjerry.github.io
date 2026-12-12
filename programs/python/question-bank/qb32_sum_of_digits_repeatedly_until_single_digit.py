# Question Bank Q 32: Sum of digits repeatedly until single digit
n = int(input("Enter a number: "))
while n >= 10:
    total = 0
    for d in str(n):
        total += int(d)
    n = total
print("Single digit result:", n)
