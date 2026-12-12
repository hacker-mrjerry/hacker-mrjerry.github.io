# DSA Program 37: Matrix subtraction
A = [[1, 2],
     [3, 4]]
B = [[5, 6],
     [7, 8]]
rows = len(A)
cols = len(A[0])
C = [[A[i][j] - B[i][j] for j in range(cols)] for i in range(rows)]
print(C)     # [[-4, -4], [-4, -4]]
