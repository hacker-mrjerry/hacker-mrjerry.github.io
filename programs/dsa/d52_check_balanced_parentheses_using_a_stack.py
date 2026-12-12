# DSA Program 52: Check balanced parentheses using a stack
def is_balanced(expr):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in expr:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if len(stack) == 0 or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0

print(is_balanced("{[()]}"))    # True
print(is_balanced("([)]"))      # False
