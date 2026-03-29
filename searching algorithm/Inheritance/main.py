# #parent class
# class Animal():
#     def __init__(self, name):
#         self.name = name
#     def speak(self):
#         print("animal makes a sound")
# #child class
# class Dog(Animal):
#     def bark(self):
#         print("dog barks")
# doggy = Dog("coffee")
# doggy.speak()
# doggy.bark()

# class Vehicle():
#     def __init__(self, make):
#         self.make = make
#     def move(self):
#         print("A vehicle moves")
# class Car(Vehicle):
#     def honk(self):
#         print("A car is a vehicle that can honk")
# cars = Car("Honda")
# cars.move()
# cars.honk()

# The Shape Calculator (Inheritance)
# Task: Calculate area using inheritance.
# Parent Class: Shape
# Method: area() -> Prints "Area not defined".
# Child Class: Rectangle(Shape)
# Attributes: length, width (in __init__).
# Method: area() -> Returns length * width.
# Child Class: Circle(Shape)
# Attributes: radius.
# Method: area() -> Returns 3.14 * radius * radius.

class Shape():
    def area():
        print("Area not defined")
class Rectangle(Shape):
    def __init__(self, length,width):
        self.length = length
        self.width = width
    def area(self):
        return(self.length * self.width)
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return(3.14 * self.radius * self.radius)
rect = Rectangle(5, 4)
print(rect.area())
circ = Circle(5)
print(circ.area())

