# Question Bank Q 6: Sales above average using list comprehension
sales = [12000, 15000, 9000, 18000, 11000]
avg = sum(sales) / len(sales)
above = [s for s in sales if s > avg]
print("Average:", avg)
print("Above average:", above)
