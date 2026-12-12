# DSA Program 54: BST Postorder traversal (Left, Right, Root)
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

def postorder(root):
    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.value, end=" ")

root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)
postorder(root)     # 20 40 30 60 80 70 50
