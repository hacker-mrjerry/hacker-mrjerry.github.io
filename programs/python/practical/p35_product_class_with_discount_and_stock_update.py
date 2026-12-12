# Program 35: Product class with discount and stock update
class Product:
    def __init__(self, name, amount, price):
        self.name = name
        self.amount = amount
        self.price = price

    def get_price(self, quantity):
        total = quantity * self.price
        if quantity >= 100:
            total = total * 0.80
        elif quantity >= 10:
            total = total * 0.90
        return total

    def make_purchase(self, quantity):
        if quantity <= self.amount:
            self.amount = self.amount - quantity
        else:
            print("Not enough stock")

p = Product("Pen", 500, 10)
print("Cost of 12 pens:", p.get_price(12))
p.make_purchase(12)
print("Stock left:", p.amount)
