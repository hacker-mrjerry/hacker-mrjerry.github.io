# DSA Program 43: Delete a node from the beginning of a singly linked list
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

def delete_beginning(head):
    if head is None:
        print("List is empty")
        return None
    print("Deleted:", head.data)
    return head.next

head = build([10, 20, 30])
head = delete_beginning(head)
show(head)
