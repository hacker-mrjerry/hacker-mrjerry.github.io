# DSA Program 55: BST Inorder, Preorder and Postorder traversals together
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

def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

def preorder(root):
    if root is not None:
        print(root.value, end=" ")
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.value, end=" ")

root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)
print("Inorder  :", end=" "); inorder(root); print()
print("Preorder :", end=" "); preorder(root); print()
print("Postorder:", end=" "); postorder(root); print()
