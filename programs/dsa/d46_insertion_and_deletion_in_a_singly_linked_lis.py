# DSA Program 46: Insertion and deletion in a singly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node

    def delete_value(self, key):
        if self.head is None:
            print("List is empty")
            return
        if self.head.data == key:
            self.head = self.head.next
            return
        temp = self.head
        while temp.next is not None and temp.next.data != key:
            temp = temp.next
        if temp.next is None:
            print("Value not found")
        else:
            temp.next = temp.next.next

    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

L = LinkedList()
for v in [10, 20, 30, 40]:
    L.insert_end(v)
L.delete_value(20)
L.display()          # 10 -> 30 -> 40 -> None
