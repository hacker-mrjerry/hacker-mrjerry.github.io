# DSA Program 34: Find duplicate elements in an array
arr = [1, 3, 2, 3, 4, 1]
seen = set()
dups = []
for x in arr:
    if x in seen and x not in dups:
        dups.append(x)
    seen.add(x)
print("Duplicates:", dups)     # [3, 1]
