# Question Bank Q 20: Numbers 1 to 50 divisible by both 3 and 5
for n in range(1, 51):
    if n % 3 == 0 and n % 5 == 0:
        print(n, end=" ")
