# Program 2: Prime numbers from 3 to 1000
for n in range(3, 1001):
    is_prime = True
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            is_prime = False
            break
    if is_prime:
        print(n, end=" ")
