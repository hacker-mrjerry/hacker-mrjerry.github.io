# DSA Program 45: Search a value in a doubly linked list and return its position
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

def search(head, key):
    temp = head
    position = 1
    while temp is not None:
        if temp.data == key:
            return position
        temp = temp.next
        position = position + 1
    return -1

head = build_dll([5, 10, 15, 20])
print("Position of 15 =", search(head, 15))    # 3
print("Position of 99 =", search(head, 99))    # -1 means not found
