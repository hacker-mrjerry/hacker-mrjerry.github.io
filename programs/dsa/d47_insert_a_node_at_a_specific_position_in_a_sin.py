# DSA Program 47: Insert a node at a specific position in a singly linked list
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

def insert_at(head, pos, data):
    new_node = Node(data)
    if pos == 1:
        new_node.next = head
        return new_node
    temp = head
    for _ in range(pos - 2):
        if temp is None:
            break
        temp = temp.next
    if temp is None:
        print("Position out of range")
        return head
    new_node.next = temp.next
    temp.next = new_node
    return head

head = build([10, 20, 40])
head = insert_at(head, 3, 30)     # position 3 (1 = first)
show(head)                        # 10 -> 20 -> 30 -> 40 -> None
