# DSA Program 9: Reverse an array
arr = [1, 2, 3, 4, 5]
left = 0
right = len(arr) - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left = left + 1
    right = right - 1
print(arr)     # [5, 4, 3, 2, 1]
