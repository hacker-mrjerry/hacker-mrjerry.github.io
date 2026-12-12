# DSA Program 15: Count the number of nodes in a singly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def build(values):
    head = None
    for v in reversed(values):
        n = Node(v)
        n.next = head
        head = n
    return head

head = build([10, 20, 30, 40])
count = 0
temp = head
while temp is not None:
    count = count + 1
    temp = temp.next
print("Number of nodes:", count)     # 4
