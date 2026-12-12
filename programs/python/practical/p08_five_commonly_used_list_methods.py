# Program 8: Five commonly used list methods
nums = [5, 2, 9]
nums.append(7)        # add at the END
nums.insert(1, 4)     # add at position 1
nums.remove(9)        # remove the value 9
last = nums.pop()     # remove the LAST item and keep it
nums.sort()           # arrange small to big
print(nums, last)
