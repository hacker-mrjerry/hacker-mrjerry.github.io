# DSA Program 18: Stack using an array with PUSH and POP
class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)
        print(x, "pushed")

    def pop(self):
        if len(self.items) == 0:
            print("Stack is empty")
            return None
        top = self.items.pop()
        print(top, "popped")
        return top

s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.pop()
print("Stack now:", s.items)
