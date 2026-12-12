# DSA Program 56: Height (depth) of a binary tree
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

def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))

root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)
print("Height =", height(root))    # 3
