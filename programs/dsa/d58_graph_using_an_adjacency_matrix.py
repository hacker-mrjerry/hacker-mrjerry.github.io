# DSA Program 58: Graph using an adjacency matrix
n = 4
matrix = [[0] * n for _ in range(n)]
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
for u, v in edges:
    matrix[u][v] = 1
    matrix[v][u] = 1
for row in matrix:
    print(row)
