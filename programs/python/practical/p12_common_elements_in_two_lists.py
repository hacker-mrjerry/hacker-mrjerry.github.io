# Program 12: Common elements in two lists
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 1]
common = []
for x in a:
    if x in b and x not in common:
        common.append(x)
print("Common elements:", common)
