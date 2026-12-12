# Question Bank Q 24: Find all occurrences of substring and starting indices
text = input("Enter text: ")
sub = input("Enter substring: ")
found = False
for i in range(len(text) - len(sub) + 1):
    if text[i:i + len(sub)] == sub:
        print("Found at index", i)
        found = True
if not found:
    print("Substring not found")
