from weapon import Weapon
from armor import Armor


class Item:
    # Quest item or material drop
    def __init__(self, name, category, price=0, description=""):
        self.name = name
        self.category = category  # "quest_item" or "material"
        self.price = price
        self.description = description


def add_item(player, item, qty=1):
    # Put potions in potions dict, everything else in inventory list
    if getattr(item, "category", None) == "potion":
        player.potions[item.name] = player.potions.get(item.name, 0) + qty
    else:
        player.inventory.append(item)


def equip_item(player, item):
    # Equip weapon or armor if player's level is high enough
    if player.level < item.required_level:
        print(f"Need Level {item.required_level}.")
        return

    if type(item) is Weapon:
        unequip_item(player, "weapon")
        player.weapon = item
    elif type(item) is Armor:
        unequip_item(player, "armor")
        player.armour = item
        player.max_hp += item.hp_bonus
        player.max_mana += item.mana_bonus
        player.hp += item.hp_bonus
        player.mana += item.mana_bonus
    else:
        print("Cannot equip this item.")
        return

    if item in player.inventory:
        player.inventory.remove(item)
    print(f"Equipped {item.name}.")


def unequip_item(player, slot):
    # Unequip weapon or armor and put it back in inventory
    if slot == "weapon" and player.weapon:
        player.inventory.append(player.weapon)
        print(f"Unequipped {player.weapon.name}.")
        player.weapon = None
    elif slot == "armor" and player.armour:
        old = player.armour
        player.max_hp -= old.hp_bonus
        player.max_mana -= old.mana_bonus
        player.hp = min(player.hp, player.max_hp)
        player.mana = min(player.mana, player.max_mana)
        player.inventory.append(old)
        print(f"Unequipped {old.name}.")
        player.armour = None


def use_potion(player, name, potion_pool, active_buffs=None):
    # Use a potion to heal HP/mana or apply a buff
    if player.potions.get(name, 0) <= 0 or name not in potion_pool:
        print("Potion not available.")
        return

    p = potion_pool[name]

    if p.hp_restore == "full":
        player.hp = player.max_hp
    else:
        player.hp = min(player.max_hp, player.hp + p.hp_restore)

    if p.mana_restore == "full":
        player.mana = player.max_mana
    else:
        player.mana = min(player.max_mana, player.mana + p.mana_restore)

    if p.buff_stat and active_buffs is not None:
        active_buffs[p.buff_stat] = {"amount": p.buff_amount, "turns": p.duration}

    player.potions[name] -= 1
    if player.potions[name] == 0:
        del player.potions[name]

    print(f"Used {name}.")


def drop_item(player, index):
    # Drop an item from inventory (quest items can't be dropped)
    if not (0 <= index < len(player.inventory)):
        print("Invalid choice.")
        return
    item = player.inventory[index]
    if getattr(item, "category", None) == "quest_item":
        print("Cannot drop quest items.")
        return
    player.inventory.pop(index)
    print(f"Dropped {item.name}.")


def show_inventory(player, potion_pool=None):
    # Inventory menu to equip, unequip, use potions, or drop items
    while True:
        print(f"\n=== {player.name}'s Inventory | Gold: {player.gold} ===")
        print(f"Weapon: {player.weapon.name if player.weapon else 'None'}")
        print(f"Armor : {player.armour.name if player.armour else 'None'}")

        print("\nItems:")
        for i, item in enumerate(player.inventory, 1):
            print(f"  {i}. {item.name}")

        print("\nPotions:")
        for name, qty in player.potions.items():
            print(f"  - {name} x{qty}")

        choice = input("\n1.Equip  2.Unequip  3.Use Potion  4.Drop  5.Exit\n> ").strip()

        if choice == "1":
            idx = input("Item #: ")
            if idx.isdigit() and 1 <= int(idx) <= len(player.inventory):
                equip_item(player, player.inventory[int(idx) - 1])
        elif choice == "2":
            unequip_item(player, input("weapon/armor: ").strip().lower())
        elif choice == "3" and potion_pool:
            if not player.potions:
                print("No potions!")
                continue
            pnames = list(player.potions.keys())
            for i, n in enumerate(pnames, 1):
                print(f"  {i}. {n} x{player.potions[n]}")
            idx = input("Potion #: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(pnames):
                use_potion(player, pnames[int(idx) - 1], potion_pool)
            else:
                print("Invalid choice.")
        elif choice == "4":
            idx = input("Item #: ")
            if idx.isdigit():
                drop_item(player, int(idx) - 1)
        elif choice == "5":
            break