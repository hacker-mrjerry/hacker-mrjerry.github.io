# Question Bank Q 12: Numbers 100 to 500 divisible by both 6 and 8
for n in range(100, 501):
    if n % 6 == 0 and n % 8 == 0:
        print(n, end=" ")
