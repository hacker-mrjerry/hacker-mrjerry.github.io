# DSA Program 8: Fibonacci series of 5 numbers using an array
fib = [0, 1]
for i in range(2, 5):
    fib.append(fib[i - 1] + fib[i - 2])
print(fib)     # [0, 1, 1, 2, 3]
