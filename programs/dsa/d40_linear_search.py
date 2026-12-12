# DSA Program 40: Linear Search
arr = [5, 8, 1, 9, 3]
target = int(input("Enter number to find: "))
position = -1
for i in range(len(arr)):
    if arr[i] == target:
        position = i
        break
if position == -1:
    print("Not found")
else:
    print("Found at index", position)
