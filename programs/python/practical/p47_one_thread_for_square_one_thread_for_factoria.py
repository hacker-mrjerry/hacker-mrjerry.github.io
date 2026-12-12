# Program 47: One thread for square, one thread for factorial, with total time
import threading
import time

def square(n, results):
    results["square"] = n * n

def factorial(n, results):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    results["factorial"] = f

n = int(input("Enter a number: "))
results = {}
start = time.time()

t1 = threading.Thread(target=square, args=(n, results))
t2 = threading.Thread(target=factorial, args=(n, results))
t1.start()
t2.start()
t1.join()
t2.join()

end = time.time()
print("Square:", results["square"])
print("Factorial:", results["factorial"])
print("Total time:", round(end - start, 6), "seconds")
