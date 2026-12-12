# DSA Program 51: Stack using a linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, x):
        n = Node(x)
        n.next = self.top
        self.top = n

    def pop(self):
        if self.top is None:
            print("Stack is empty")
            return None
        x = self.top.data
        self.top = self.top.next
        return x

s = Stack()
s.push(10)
s.push(20)
s.push(30)
print("Popped:", s.pop())    # 30
