# DSA Program 59: Binary Search on a sorted array
arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target = int(input("Enter number to search: "))
low = 0
high = len(arr) - 1
found = -1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        found = mid
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
if found == -1:
    print("Not found")
else:
    print("Found at index", found)
