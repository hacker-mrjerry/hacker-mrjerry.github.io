# DSA Program 35: Matrix multiplication
A = [[1, 2],
     [3, 4]]
B = [[5, 6],
     [7, 8]]
n = 2
C = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        for k in range(n):
            C[i][j] = C[i][j] + A[i][k] * B[k][j]
print(C)     # [[19, 22], [43, 50]]
