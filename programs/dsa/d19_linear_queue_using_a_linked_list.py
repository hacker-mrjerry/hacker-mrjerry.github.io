# DSA Program 19: Linear queue using a linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        n = Node(data)
        if self.rear is None:
            self.front = n
            self.rear = n
        else:
            self.rear.next = n
            self.rear = n

    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return None
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return data

q = Queue()
q.enqueue(5)
q.enqueue(8)
q.enqueue(9)
print("Removed:", q.dequeue())   # 5
