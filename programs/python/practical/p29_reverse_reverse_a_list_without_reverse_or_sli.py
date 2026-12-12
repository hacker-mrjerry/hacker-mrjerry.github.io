# Program 29: reverse() - reverse a list without reverse() or slicing
def reverse(items):
    left = 0
    right = len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left = left + 1
        right = right - 1
    return items

print(reverse([1, 2, 3, 4, 5]))
