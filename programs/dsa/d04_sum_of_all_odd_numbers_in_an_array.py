# DSA Program 4: Sum of all odd numbers in an array
arr = [3, 8, 5, 12, 7]
total = 0
for x in arr:
    if x % 2 != 0:
        total = total + x
print("Sum of odd numbers =", total)   # 3 + 5 + 7 = 15
