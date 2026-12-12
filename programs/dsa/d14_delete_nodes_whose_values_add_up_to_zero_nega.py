# DSA Program 14: Delete nodes whose values add up to zero (negatives allowed)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def build(values):
    head = None
    for v in reversed(values):
        n = Node(v)
        n.next = head
        head = n
    return head

def to_list(head):
    out = []
    while head is not None:
        out.append(head.data)
        head = head.next
    return out

def remove_zero_sum(values):
    result = list(values)
    found = True
    while found:
        found = False
        for i in range(len(result)):
            total = 0
            for j in range(i, len(result)):
                total = total + result[j]
                if total == 0:
                    result = result[:i] + result[j + 1:]
                    found = True
                    break
            if found:
                break
    return result

head = build([3, 4, -7, 5, -6, 6])
head = build(remove_zero_sum(to_list(head)))
temp = head
while temp is not None:
    print(temp.data, end=" -> ")
    temp = temp.next
print("None")
