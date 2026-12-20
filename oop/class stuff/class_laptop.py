class Laptop:
    def __init__(self, name, year, model, hd):
        
        self.name = name
        self.year = year
        self.model = model
        self.hd = hd


    def battery_full(self):
        print("fully charghed")


    def battery_low(self):
        print("battery low, please charge")



laptop1 = Laptop("Aspire 3 15", "2025", "Windows11", "1080")
print(laptop1.name, laptop1.year, laptop1.model, laptop1.hd)
laptop1.battery_full()
laptop1.battery_low()


laptop2 = Laptop("Aspire 3 14", "2024", "Windows10", "900")
print(laptop2.name, laptop2.year, laptop2.model, laptop2.hd)
laptop2.battery_full()
laptop2.battery_low()



# a class is just like a blueprint
# object is a instance
# the class is the parent
# the object is the child 
