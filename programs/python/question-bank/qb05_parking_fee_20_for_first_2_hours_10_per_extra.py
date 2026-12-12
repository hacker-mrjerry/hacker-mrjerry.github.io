# Question Bank Q 5: Parking fee: 20 for first 2 hours, 10 per extra hour or part
import math
hours = float(input("Enter parking hours: "))
if hours <= 2:
    fee = 20
else:
    fee = 20 + 10 * math.ceil(hours - 2)
print("Parking fee: Rs.", fee)
