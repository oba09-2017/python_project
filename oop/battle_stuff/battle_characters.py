from battle_character import Character, random
class Ninja(Character):
    def special_attack(self, enemy): # Method overriding
        damage = random.randint(20, 35)
        enemy.health -= damage
        print(f"{self.name} Kamehameha for {damage}points damage!")

class NormalHuman(Character):
    pass

class Sonic(Character):
    def special_attack(self, enemy):
        damage = random.randint(15, 20)
        enemy.health -= damage
        print(f"{self.name} uses Tornado for {damage}points damage!")