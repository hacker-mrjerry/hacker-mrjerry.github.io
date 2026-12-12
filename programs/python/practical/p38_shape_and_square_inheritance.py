# Program 38: Shape and Square (inheritance)
class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

s = Shape()
q = Square(4)
print("Shape area:", s.area())
print("Square area:", q.area())
