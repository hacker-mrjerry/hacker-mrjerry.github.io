# Program 37: Circle class: area and perimeter
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = math.pi * self.radius ** 2
        print("Area:", round(area, 2))

    def calculate_perimeter(self):
        perimeter = 2 * math.pi * self.radius
        print("Perimeter:", round(perimeter, 2))

c = Circle(5)
c.calculate_area()
c.calculate_perimeter()
