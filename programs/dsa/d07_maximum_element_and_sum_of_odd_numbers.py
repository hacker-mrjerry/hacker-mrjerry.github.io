# DSA Program 7: Maximum element and sum of odd numbers
arr = [3, 8, 5, 12, 7]
maximum = arr[0]
odd_sum = 0
for x in arr:
    if x > maximum:
        maximum = x
    if x % 2 != 0:
        odd_sum = odd_sum + x
print("Maximum =", maximum)           # 12
print("Sum of odd numbers =", odd_sum)  # 15
