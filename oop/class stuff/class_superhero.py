
class Superhero:
    def __init__(self, superhero_name, name, power):
        
        self.superhero_name = superhero_name
        self.name = name
        self.power = power
        
    def introduce_superhero(self):
       print(f" hi i am {self.name}, i act as {self.superhero_name}, and my power is {self.power}")

class FlyingHero(Superhero):
    def __init__(self, superhero_name, name, power):
        super().__init__(superhero_name, name, power)

    def flying(self):
        print("flying")


class SpiderHero(Superhero):
    def __init__(self, superhero_name, name, power):
        super().__init__(superhero_name, name, power)

    def webbing(self):
        print("webbing someone")


class StrongHero(Superhero):
    def __init__(self, superhero_name, name, power):
        super().__init__(superhero_name, name, power)

    def strength(self):
        print("figthing")


Superhero1 = FlyingHero("Superman", "Christopher Reeve ", "flying")
Superhero1.introduce_superhero()
Superhero1.flying()

Superhero2 = SpiderHero("Spiderman", "Tom Holland", "web")
Superhero2.introduce_superhero()
Superhero2.webbing()

Superhero3 = StrongHero("Hulk", "pass", "Strength")
Superhero3.introduce_superhero()
Superhero3.strength
