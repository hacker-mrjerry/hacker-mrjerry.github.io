# Question Bank Q 8: Multiplication table up to ending multiplier with while loop
n = int(input("Enter number: "))
end = int(input("Enter ending multiplier: "))
i = 1
while i <= end:
    print(n, "x", i, "=", n * i)
    i += 1
