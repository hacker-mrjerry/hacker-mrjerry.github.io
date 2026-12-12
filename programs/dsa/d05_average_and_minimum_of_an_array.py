# DSA Program 5: Average and minimum of an array
arr = [4, 9, 2, 7]
total = 0
smallest = arr[0]
for x in arr:
    total = total + x
    if x < smallest:
        smallest = x
average = total / len(arr)
print("Average =", average)     # 22 / 4 = 5.5
print("Minimum =", smallest)    # 2
