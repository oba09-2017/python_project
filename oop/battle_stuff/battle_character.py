import random

class Character:
    def __init__(self, name, ability):
        self.name = name
        self.ability = ability
        self.health = 100

    def attack(self, enemy):
        damage = random.randint(1, 10) # generate a random number for the amount of damage
        enemy.health -= damage # deduct damage from the enemy's health
        print(f"{self.name} attacks with {self.ability} for {damage}points damage!")

    def heal(self):
        heal_amount = random.randint(1, 5) # generate random heal amount
        self.health += heal_amount
        self.health = min(100, self.health) # prevent the health from exceeding 100
        print(f"{self.name} heals by {heal_amount} points!")

    def special_attack(self, enemy):
        damage = random.randint(10, 12)
        enemy.health -= damage
        print(f"{self.name} throws a heavy stone for {damage}points damage!")

    def is_alive(self):
        return self.health > 0
    
    def show_health(self):
        return f"{self.health}"