# DSA Program 44: Create a doubly linked list and count its elements
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def build_dll(values):
    head = None
    last = None
    for v in values:
        n = DNode(v)
        if head is None:
            head = n
        else:
            last.next = n
            n.prev = last
        last = n
    return head

def show_dll(head):
    temp = head
    while temp is not None:
        print(temp.data, end=" <-> ")
        temp = temp.next
    print("None")

def count_dll(head):
    count = 0
    temp = head
    while temp is not None:
        count = count + 1
        temp = temp.next
    return count

head = build_dll([5, 10, 15, 20])
show_dll(head)
print("Count =", count_dll(head))     # 4
