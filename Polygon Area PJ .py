# Program to calculate area of different polygons using OOP concepts

class Polygon:
    def area(self):
        pass


class Triangle(Polygon):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


class Rectangle(Polygon):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Square(Polygon):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


# Taking input from user
print("Choose a shape to calculate area:")
print("1. Triangle")
print("2. Rectangle")
print("3. Square")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    shape = Triangle(b, h)

elif choice == 2:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    shape = Rectangle(l, w)

elif choice == 3:
    s = float(input("Enter side: "))
    shape = Square(s)

else:
    print("Invalid choice")
    shape = None

if shape:
    print("Area:", shape.area())