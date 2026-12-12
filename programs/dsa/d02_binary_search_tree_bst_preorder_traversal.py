# DSA Program 2: Binary Search Tree (BST): Preorder traversal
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

def preorder(root):
    if root is not None:
        print(root.value, end=" ")   # 1. visit root
        preorder(root.left)           # 2. go left
        preorder(root.right)          # 3. go right

root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)
preorder(root)
