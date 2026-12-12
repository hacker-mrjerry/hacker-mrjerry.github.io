# Program 32: Function is_prime(n) returns True or False
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

num = int(input("Enter a number: "))
print(is_prime(num))
