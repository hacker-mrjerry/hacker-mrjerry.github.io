# DSA Program 21: Reverse a string using a stack
text = "hello"
stack = []
for ch in text:
    stack.append(ch)          # push every letter
reversed_text = ""
while len(stack) > 0:
    reversed_text = reversed_text + stack.pop()   # pop gives the last letter first
print(reversed_text)          # olleh
