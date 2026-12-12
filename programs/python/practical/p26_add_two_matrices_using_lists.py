# Program 26: Add two matrices using lists
def read_matrix(name, rows, cols):
    m = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(int(input(name + "[" + str(i) + "][" + str(j) + "]: ")))
        m.append(row)
    return m

rows = int(input("Rows: "))
cols = int(input("Columns: "))
A = read_matrix("A", rows, cols)
B = read_matrix("B", rows, cols)
C = [[A[i][j] + B[i][j] for j in range(cols)] for i in range(rows)]
print("Result:")
for row in C:
    print(row)
