from weapon import Weapon, weapon_pool
from armor import Armor, armor_pool

SELL_RATIO = 0.5


def get_sell_price(item):
    # Sell price is half of the buy price
    return max(1, round(item.price * SELL_RATIO))


def buy(player, pool, title):
    # Show items in a shop category and let player buy one
    items = list(pool.values())
    print(f"\n=== {title} | Gold: {player.gold} ===")
    for i, item in enumerate(items, 1):
        if type(item) is Weapon or type(item) is Armor:
            req = f"Lv.{item.required_level}"
        else:
            req = ""
        print(f"  {i}. {item.name} {req} - {item.price}G")

    idx = input("Buy # (0 back): ").strip()
    if not idx.isdigit() or not (1 <= int(idx) <= len(items)):
        return

    item = items[int(idx) - 1]
    if player.gold < item.price:
        print("Not enough gold.")
        return

    player.gold -= item.price
    if type(item) is Weapon or type(item) is Armor:
        player.inventory.append(item)
    elif item.category == "potion":
        player.potions[item.name] = player.potions.get(item.name, 0) + 1
    else:
        player.inventory.append(item)
    print(f"Bought {item.name}.")


def sell(player, potion_pool=None):
    # Let player sell items or potions for gold
    items = []
    for x in player.inventory:
        if type(x) is Weapon or type(x) is Armor:
            if x.price > 0:
                items.append(("inv", x))
        elif x.category != "quest_item" and x.price > 0:
            items.append(("inv", x))

    if potion_pool:
        items += [("potion", potion_pool[n]) for n, q in player.potions.items() if n in potion_pool and q > 0]

    if not items:
        print("Nothing to sell.")
        return

    print(f"\n=== Sell | Gold: {player.gold} ===")
    for i, (kind, item) in enumerate(items, 1):
        qty = f" x{player.potions[item.name]}" if kind == "potion" else ""
        print(f"  {i}. {item.name}{qty} - {get_sell_price(item)}G")

    idx = input("Sell # (0 back): ").strip()
    if not idx.isdigit() or not (1 <= int(idx) <= len(items)):
        return

    kind, item = items[int(idx) - 1]
    player.gold += get_sell_price(item)
    if kind == "inv":
        player.inventory.remove(item)
    else:
        player.potions[item.name] -= 1
        if player.potions[item.name] == 0:
            del player.potions[item.name]
    print(f"Sold {item.name}.")


def village_shop(player, potion_pool=None):
    # Village shop menu for buying and selling
    while True:
        choice = input(f"\n=== Shop | Gold: {player.gold} ===\n1.Weapons  2.Armor  3.Potions  4.Sell  5.Exit\n> ").strip()
        if choice == "1":
            buy(player, weapon_pool, "Weapons")
        elif choice == "2":
            buy(player, armor_pool, "Armor")
        elif choice == "3" and potion_pool:
            buy(player, potion_pool, "Potions")
        elif choice == "4":
            sell(player, potion_pool)
        elif choice == "5":
            break