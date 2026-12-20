class Caluator:
    is_digital = True
    is_on_phone = False
    
    def __init__(self, name):
        self.name = name
    
    
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        return a / b
    

Casio_caluator = Caluator("Casio")
ibm_caluator = Caluator("IBM")
print(Casio_caluator.add(3, 6))
print(Casio_caluator.subtract(3, 6))
print(Casio_caluator.multiply(3, 6))
print(Casio_caluator.divide(3, 6))


print(Casio_caluator.name)
print(Casio_caluator.is_digital)
print(Casio_caluator.is_on_phone)
print(ibm_caluator.name)
print(ibm_caluator.is_digital)
print(ibm_caluator.is_on_phone)

