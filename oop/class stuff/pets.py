class Pet:
    def __init__(self, name):
        self.name = name
        self.energy = 50
        self.hunger = 50
        self.happiness = 50
        self.health = 70
    
    def eat(self):
        self.energy += 5
        self.hunger -= 15
        self.happiness += 3
        self.health += 2
        print(f"{self.name} is eating")

    def sleep(self):
        self.energy += 20
        self.hunger += 10
        self.health += 5
        print(f"{self.name} is sleeping")

    def play(self):
        self.energy -= 15
        self.hunger += 10
        self.happiness += 15
        self.health -= 5
        print(f"{self.name} is playing")

    def show_status(self):
        print(f"{self.name}'s status")
        print(f"Energy: {self.energy}")
        print(f"Hunger: {self.hunger}")
        print(f"Happiness: {self.happiness} ")
        print(f"Health: {self.health}")

    def is_game_over(self):
        if self.energy <= 0:
            print(f"{self.name} is  has collapsed from tired")
            return True
        if self.hunger >= 100:
            print(f"{self.name} is has collapsed from hunger")
            return True
        if self.happiness <= 0:
            print(f"{self.name} is ran away")
            return True
        if self.health <= 0:
            print(f"{self.name} is DEAD")
            return True
        

        return False

class Dog(Pet):
    def special_activity(self):
        print(f"{self.name} is detecting chemical changes")

class GoldFish(Pet):
    def special_activity(self):
        print(f"{self.name} is possesing a rare biological superpower")


name_input = input("Enter your pet's name: ")

pet_type = input("Choose pet type (dog/fish): ").lower()
if pet_type == "dog":
    my_pet = Dog(name_input)
else:
    my_pet = GoldFish(name_input)

while True:
    print("""
    1. eat
    2. sleep
    3. play
    4. special_ activity
    5. end game
""")
    choice = input("Select an option: ")
    if choice == "1":
        my_pet.eat()
    elif choice == "2":
        my_pet.sleep()
    elif choice == "3":
        my_pet.play()
    elif choice == "4":
        my_pet.special_activity()
    elif choice == "5":
       my_pet.show_status()
    elif choice == "6":
        break
    else:
        print("Try again")

    if my_pet.is_game_over():
        print("GAME OVER")
        break