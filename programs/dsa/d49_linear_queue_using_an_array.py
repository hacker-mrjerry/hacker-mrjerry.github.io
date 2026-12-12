# DSA Program 49: Linear queue using an array
class LinearQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.size = size
        self.front = 0
        self.rear = -1

    def enqueue(self, x):
        if self.rear == self.size - 1:
            print("Queue is full")
            return
        self.rear = self.rear + 1
        self.data[self.rear] = x

    def dequeue(self):
        if self.front > self.rear:
            print("Queue is empty")
            return None
        x = self.data[self.front]
        self.front = self.front + 1
        return x

q = LinearQueue(3)
q.enqueue(5)
q.enqueue(8)
q.enqueue(9)
q.enqueue(11)                  # Queue is full
print("Removed:", q.dequeue()) # 5
