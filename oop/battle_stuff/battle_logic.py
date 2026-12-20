
# Create Character class


# Game logic
from battle_characters import Ninja, NormalHuman, Sonic, random
print("Choose your character: ")
print("1: Ninja")
print("2: Sonic")
print("3: Human")
choice = 0
while True:
    try:
        choice = int(input("Enter number: "))
    except ValueError:
        print("try again")
        continue
    
    if choice < 1 or choice > 3:
        print("try again")

    break
name = input("Enter your name: ")

if choice == 1:
    player = Ninja(name, "Sword")
elif choice == 2:
    player = Sonic(name, "speed punch")
else:
    player = NormalHuman(name, "Punch")


enemy_choice = random.randint(1, 3)

if enemy_choice == 1:
    enemy = Ninja("computer", "Sword")
elif enemy_choice == 2:
    enemy = Sonic("computerr", "Magic staff")
else:
    enemy = NormalHuman("computer", "Punch")



counter = 3

print("\nBATTLE START\n")

while player.is_alive() and enemy.is_alive():
    print("\n Your turn")
    print(f"{player.name}: {player.show_health()}..........{enemy.name}: {enemy.show_health()}")

    print("\nChoose action:")
    print("1 - Attack")
    print("2 - Special Move")
    print("3 - Heal")

    action = input("Enter Choice: ")

    if action == "1":
        player.attack(enemy)
    elif action == "2":
        if counter > 0:
            player.special_attack(enemy)
            counter -= 1
        else:
            print("you have ran out of special attacks")
            player.attack(enemy)      
    elif action == "3":
        player.heal()
    else:
        print("Invalid move!")

    # Enemy attacks
    if enemy.is_alive():
        random_move = random.randint(1, 3)

        if random_move == 1:
            enemy.attack(player)
        elif random_move == 2:
                    if counter > 0:
                        enemy.special_attack(player)
                        counter -= 1
                    else:
                        print("you have ran out of special attacks")
                        enemy.special_attack(player)
        elif random_move == 3:
            enemy.heal()
        else:
            print("Invalid move!")

print("\n GAME OVER!")

if player.is_alive():
    print("You win!")
else:
    print("You lose!")


