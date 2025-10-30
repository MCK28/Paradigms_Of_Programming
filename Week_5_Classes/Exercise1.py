class Circle:
    def __init__(self, radius):
        self._radius = radius

    def perimeter(self):
        return 2*3.14*self._radius

    def area(self):
        return 3.14*(self._radius**2)

c = Circle(10)
print(c.perimeter())
print(c.area())