class Vehicle:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def move(self):
        print(f"{self.name} is driving with 4 wheels")

    
    
class Speed_Car(Vehicle):

    def move(self):
       print(f"{self.name} is driving with 4 wheels and goes so fast") 
car1 = Speed_Car("Lamborghini", "red")

class Boat(Vehicle):
     
     def move(self):
         print(f"{self.name} is saling")
boat1 = Boat("Santa María", "yellow")

class Airplane(Vehicle):
     
     def move(self):
         print(f"{self.name} is has 3 wheels")
Airplane1 = Airplane("Emirate", "white")

class MotorCycle(Vehicle):
     
     def move(self):
         print(f"{self.name} is has 2 wheels")
MotorCycle1 = MotorCycle("santia", "yellow")
    
