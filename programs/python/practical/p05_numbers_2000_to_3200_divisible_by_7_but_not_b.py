# Program 5: Numbers 2000 to 3200 divisible by 7 but not by 5
for n in range(2000, 3201):
    if n % 7 == 0 and n % 5 != 0:
        print(n, end=" ")
