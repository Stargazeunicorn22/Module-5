import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius

user_radius = float(input("Enter the radius of the circle: "))
my_circle = Circle(user_radius)

print("Area of the circle:", round(my_circle.area(), 2))
print("Perimeter of the circle:", round(my_circle.perimeter(), 2))
