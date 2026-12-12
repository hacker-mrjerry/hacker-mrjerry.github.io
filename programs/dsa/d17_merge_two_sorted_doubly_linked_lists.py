# DSA Program 17: Merge two sorted doubly linked lists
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

def merge(a, b):
    dummy = Node(0)
    tail = dummy
    while a is not None and b is not None:
        if a.data <= b.data:
            pick = a
            a = a.next
        else:
            pick = b
            b = b.next
        tail.next = pick
        pick.prev = tail
        tail = pick
    rest = a if a is not None else b
    tail.next = rest
    if rest is not None:
        rest.prev = tail
    head = dummy.next
    if head is not None:
        head.prev = None
    return head

def show(head):
    temp = head
    while temp is not None:
        print(temp.data, end=" <-> ")
        temp = temp.next
    print("None")

show(merge(build([1, 4, 7]), build([2, 3, 8])))
