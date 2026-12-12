# Program 11: Sum and product of all elements in a list
nums = [2, 3, 4, 5]
total = 0
product = 1
for n in nums:
    total = total + n
    product = product * n
print("Sum =", total)
print("Product =", product)
