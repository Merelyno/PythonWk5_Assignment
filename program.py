# Vehicle class
class Vehicle:
    def move(self):
        pass


# Car class
class Car(Vehicle):
    def move(self):
        return "Driving"

#Plane class
class Plane(Vehicle):
    def move(self):
        return "Flying" 

#Bicycle class
class Bicycle(Vehicle):
    def move(self):
        return "Pedaling"

#How it works
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Bicycle()]

    for v in vehicles:
        print(f"{v.__class__.__name__}: {v.move()}")
