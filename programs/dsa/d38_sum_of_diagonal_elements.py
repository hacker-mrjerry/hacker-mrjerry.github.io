# DSA Program 38: Sum of diagonal elements
m = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]
total = 0
for i in range(len(m)):
    total = total + m[i][i]
print("Diagonal sum =", total)     # 1 + 5 + 9 = 15
