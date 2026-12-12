# DSA Program 42: Reverse the elements of a singly linked list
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

def show(head):
    temp = head
    while temp is not None:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("None")

head = build([1, 2, 3, 4])
values = []
temp = head
while temp is not None:
    values.append(temp.data)
    temp = temp.next
reversed_values = []
i = len(values) - 1
while i >= 0:
    reversed_values.append(values[i])
    i = i - 1
head = build(reversed_values)
show(head)
