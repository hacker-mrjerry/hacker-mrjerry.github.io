# DSA Program 10: Transpose of a matrix (rows become columns)
m = [[1, 2, 3],
     [4, 5, 6]]
rows = len(m)
cols = len(m[0])
t = [[0] * rows for _ in range(cols)]
for i in range(rows):
    for j in range(cols):
        t[j][i] = m[i][j]
print(t)      # [[1, 4], [2, 5], [3, 6]]
