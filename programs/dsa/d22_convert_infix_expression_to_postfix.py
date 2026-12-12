# DSA Program 22: Convert infix expression to postfix
def precedence(op):
    if op in "+-":
        return 1
    if op in "*/":
        return 2
    return 0

def infix_to_postfix(expr):
    stack = []
    output = []
    for ch in expr:
        if ch.isalnum():
            output.append(ch)
        elif ch == "(":
            stack.append(ch)
        elif ch == ")":
            while len(stack) > 0 and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()
        else:
            while len(stack) > 0 and stack[-1] != "(" and precedence(stack[-1]) >= precedence(ch):
                output.append(stack.pop())
            stack.append(ch)
    while len(stack) > 0:
        output.append(stack.pop())
    return "".join(output)

print(infix_to_postfix("a+b*c"))     # abc*+
print(infix_to_postfix("(a+b)*c"))   # ab+c*
