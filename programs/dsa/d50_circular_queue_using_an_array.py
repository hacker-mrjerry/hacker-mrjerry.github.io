# DSA Program 50: Circular queue using an array
class CircularQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.size = size
        self.front = 0
        self.rear = 0
        self.count = 0

    def enqueue(self, x):
        if self.count == self.size:
            print("Queue is full")
            return
        self.data[self.rear] = x
        self.rear = (self.rear + 1) % self.size
        self.count = self.count + 1

    def dequeue(self):
        if self.count == 0:
            print("Queue is empty")
            return None
        x = self.data[self.front]
        self.front = (self.front + 1) % self.size
        self.count = self.count - 1
        return x

q = CircularQueue(3)
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)                   # Queue is full
print("Removed:", q.dequeue()) # 1
q.enqueue(4)                   # goes to the free spot at the start
