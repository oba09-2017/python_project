class Person:
    def __init__(self, name, age, skin_color, hobbies):
        self.name = name
        self.age = age
        self.skin_color = skin_color
        self.hobbies = hobbies

    def introduce_self(self):
        

        print(f"Hi, my name is {self.name}. I am {self.age} years old with {self.skin_color} skin. My hobbies are  {", ".join(self.hobbies[0:-1])} and {(self.hobbies[-1])} ")

Person1 = Person("oba", 8, "brown", ["coding", "football", "reading"])
Person1.introduce_self()


