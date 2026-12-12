# Question Bank Q 10: Numbers divisible by 3 and not divisible by 3 (comprehensions)
nums = [int(x) for x in input("Enter integers separated by space: ").split()]
div3 = [x for x in nums if x % 3 == 0]
not_div3 = [x for x in nums if x % 3 != 0]
print("Divisible by 3:", div3)
print("Not divisible by 3:", not_div3)
