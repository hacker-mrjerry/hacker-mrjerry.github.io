# DSA Program 1: Insert an element at a given position in an array
arr = [10, 20, 30, 40]
pos = 2          # insert at index 2
val = 25
arr.append(0)    # make room at the end
for i in range(len(arr) - 1, pos, -1):
    arr[i] = arr[i - 1]   # shift items one step to the right
arr[pos] = val
print(arr)       # [10, 20, 25, 30, 40]
