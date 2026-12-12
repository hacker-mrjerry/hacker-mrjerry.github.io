# DSA Program 48: Delete from the beginning and from the end of a doubly linked list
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

def delete_beginning(head):
    if head is None:
        return None
    head = head.next
    if head is not None:
        head.prev = None
    return head

def delete_end(head):
    if head is None or head.next is None:
        return None
    temp = head
    while temp.next is not None:
        temp = temp.next
    temp.prev.next = None
    return head

head = build_dll([1, 2, 3, 4])
head = delete_beginning(head)
show_dll(head)          # 2 <-> 3 <-> 4 <-> None
head = delete_end(head)
show_dll(head)          # 2 <-> 3 <-> None
