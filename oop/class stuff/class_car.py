class Car:
    def __init__(self, name, color, model, year):
        
        self.name = name
        self.color = color 
        self.model = model
        self.year = year


    def showObject(self):
        print(self.name, self.color, self.model, self)


    def drive(self):
        print("Driving....")


    def stop(self):
        print("stopping")


car1 = Car("Lamborghini", "red", "Aventador", "2025")
car1.showObject()
car1.drive()
car1.stop()

car2 = Car("Porsche", "red", "911 GT3 RS (992.2)", "2025")
car2.showObject()
car2.drive()
car2.stop()


