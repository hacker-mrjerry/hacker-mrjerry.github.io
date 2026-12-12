# Program 28: unique() - keep only unique items, in original order
def unique(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result

print(unique([3, 1, 3, 2, 1, 5]))
