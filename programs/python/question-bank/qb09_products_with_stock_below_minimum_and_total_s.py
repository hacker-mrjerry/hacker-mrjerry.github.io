# Question Bank Q 9: Products with stock below minimum and total stock (dictionary)
stock = {"P101": 25, "P102": 4, "P103": 12, "P104": 2}
minimum = int(input("Minimum quantity: "))
total = 0
for code, qty in stock.items():
    total += qty
    if qty < minimum:
        print("Low stock:", code, qty)
print("Total stock:", total)
