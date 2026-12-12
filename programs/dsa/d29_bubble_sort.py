# DSA Program 29: Bubble Sort
arr = [64, 34, 25, 12, 22]
n = len(arr)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)      # [12, 22, 25, 34, 64]
