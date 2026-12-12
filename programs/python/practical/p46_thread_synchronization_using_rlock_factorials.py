# Program 46: Thread synchronization using RLock (factorials)
import threading

lock = threading.RLock()

def factorial(n, label):
    with lock:
        result = 1
        for i in range(1, n + 1):
            result = result * i
        print(label, ": factorial of", n, "is", result)

n1 = int(input("First number: "))
n2 = int(input("Second number: "))
t1 = threading.Thread(target=factorial, args=(n1, "Thread 1"))
t2 = threading.Thread(target=factorial, args=(n2, "Thread 2"))
t1.start()
t2.start()
t1.join()
t2.join()
