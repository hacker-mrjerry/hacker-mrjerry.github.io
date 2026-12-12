# DSA Program 6: Common elements of two arrays
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common = []
for x in a:
    if x in b and x not in common:
        common.append(x)
print("Common elements:", common)    # [4, 5]
