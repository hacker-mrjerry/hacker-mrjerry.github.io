# DSA Program 25: Build an expression tree from postfix
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def build_tree(postfix):
    stack = []
    for ch in postfix:
        node = Node(ch)
        if ch.isalnum():
            stack.append(node)
        else:
            node.right = stack.pop()
            node.left = stack.pop()
            stack.append(node)
    return stack.pop()

def show_infix(root):
    if root.left is None and root.right is None:
        return root.value
    return "(" + show_infix(root.left) + root.value + show_infix(root.right) + ")"

tree = build_tree("ab+cd*-")
print(show_infix(tree))     # ((a+b)-(c*d))
