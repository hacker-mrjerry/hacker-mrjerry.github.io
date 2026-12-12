# DSA Program 23: Binary Search Tree: create, insert and delete
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def find_min(node):
    while node.left is not None:
        node = node.left
    return node

def delete(root, key):
    if root is None:
        return None
    if key < root.value:
        root.left = delete(root.left, key)
    elif key > root.value:
        root.right = delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        smallest = find_min(root.right)
        root.value = smallest.value
        root.right = delete(root.right, smallest.value)
    return root

def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)
root = delete(root, 20)     # delete a leaf
inorder(root)               # 30 40 50 60 70 80
