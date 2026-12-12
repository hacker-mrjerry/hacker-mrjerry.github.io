# Question Bank Q 15: Check whether a number is prime
n = int(input("Enter a number: "))
prime = n > 1
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
        prime = False
        break
print("Prime" if prime else "Not prime")
