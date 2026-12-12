# DSA Program 60: Remove duplicates from a sorted linked list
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

def remove_duplicates(head):
    temp = head
    while temp is not None and temp.next is not None:
        if temp.data == temp.next.data:
            temp.next = temp.next.next
        else:
            temp = temp.next
    return head

head = build([3, 3, 4, 5])
head = remove_duplicates(head)
show(head)          # 3 -> 4 -> 5 -> None
