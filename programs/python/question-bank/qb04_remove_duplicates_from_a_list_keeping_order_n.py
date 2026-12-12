# Question Bank Q 4: Remove duplicates from a list keeping order (no set)
nums = [1, 2, 2, 3, 1, 4]
result = []
for x in nums:
    if x not in result:
        result.append(x)
print(result)
