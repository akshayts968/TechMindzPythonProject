from player import Warrior, Assassin, Archer, Mage
from weapon import weapon_pool
from armor import armor_pool


def start():
    name = input("Enter Player Name: ").strip()

    class_map = {
        "1": Warrior,
        "2": Mage,
        "3": Archer,
        "4": Assassin,
    }

    while True:
        choice = input("Enter the Player class\n1. Warrior\n2. Mage\n3. Archer\n4. Assassin\n> ")
        if choice in class_map:
            player = class_map[choice](name)
            break
        else:
            print("Wrong Player class selection")

    player.weapon = weapon_pool["Wooden Sword"]
    player.armour = armor_pool["Cloth Tunic"]
    return player


player = start()