class Vehicle:
    def __init__(self, speed, mileage):
        self.speed = speed
        self.mileage = mileage
    
ferrari = Vehicle(300, 22)

print("The ferrari's max speed is: ", ferrari.speed)
print("Ferrari's mileage is: ", ferrari.mileage)

mclaren = Vehicle(280, 19)

print("The mclaren's max speed is: ", mclaren.speed)
print("Mclaren's mileage is: ", mclaren.mileage)