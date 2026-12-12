# Program 49: Check prime with invalid input handling
try:
    n = int(input("Enter a number: "))
    if n < 2:
        print(n, "is not prime")
    else:
        prime = True
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                prime = False
                break
        if prime:
            print(n, "is prime")
        else:
            print(n, "is not prime")
except ValueError:
    print("Invalid input! Please type a whole number.")
