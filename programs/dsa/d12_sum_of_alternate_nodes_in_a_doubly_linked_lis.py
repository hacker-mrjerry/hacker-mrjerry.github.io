# DSA Program 12: Sum of alternate nodes in a doubly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def build(values):
    head = None
    last = None
    for v in values:
        n = Node(v)
        if head is None:
            head = n
        else:
            last.next = n
            n.prev = last
        last = n
    return head

def alternate_sum(head):
    total = 0
    temp = head
    position = 1
    while temp is not None:
        if position % 2 == 1:
            total = total + temp.data
        temp = temp.next
        position = position + 1
    return total

head = build([1, 2, 3, 4, 5])
print("Sum of alternate nodes:", alternate_sum(head))   # 1 + 3 + 5 = 9
