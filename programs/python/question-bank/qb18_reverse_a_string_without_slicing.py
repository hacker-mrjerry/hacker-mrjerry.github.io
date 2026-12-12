# Question Bank Q 18: Reverse a string without slicing
s = input("Enter string: ")
r = ""
for ch in s:
    r = ch + r
print(r)
