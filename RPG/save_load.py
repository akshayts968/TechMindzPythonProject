import json
import os
from player import Warrior, Mage, Archer, Assassin
from weapon import Weapon, weapon_pool
from armor import Armor, armor_pool
from inventory import Item

SAVE_FILE = "savegame.json"

CLASS_MAP = {
    "Warrior": Warrior,
    "Mage": Mage,
    "Archer": Archer,
    "Assassin": Assassin,
}


def _serialize_item(item):
    # Turn an item object into a dict so json can save it
    if type(item) is Weapon:
        return {"type": "weapon", "name": item.name}
    if type(item) is Armor:
        return {"type": "armor", "name": item.name}
    return {
        "type": "item",
        "name": item.name,
        "category": getattr(item, "category", "material"),
        "price": getattr(item, "price", 0),
        "description": getattr(item, "description", ""),
    }


def _deserialize_item(entry):
    # Turn a saved dict back into a Weapon, Armor, or Item
    kind = entry.get("type")
    name = entry.get("name")
    if kind == "weapon":
        return weapon_pool.get(name)
    if kind == "armor":
        return armor_pool.get(name)
    return Item(
        name,
        entry.get("category", "material"),
        entry.get("price", 0),
        entry.get("description", ""),
    )


def save_game(player, elapsed_time):
    # Save player progress to json file
    data = {
        "elapsed_time": elapsed_time,
        "player": {
            "name": player.name,
            "cls": player.cls,
            "level": player.level,
            "exp": player.exp,
            "max_hp": player.max_hp,
            "hp": player.hp,
            "max_mana": player.max_mana,
            "mana": player.mana,
            "attack": player.attack,
            "defence": player.defence,
            "gold": player.gold,
            "crit_chance": player.crit_chance,
            "crit_damage": player.crit_damage,
            "weapon": player.weapon.name if player.weapon else None,
            "armour": player.armour.name if player.armour else None,
            "potions": player.potions,
            "inventory": [_serialize_item(item) for item in player.inventory],
            "boss_defeated": player.boss_defeated,
            "enemies_defeated": player.enemies_defeated,
        },
    }
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print("Game saved!")
    except OSError as e:
        print(f"Failed to save game: {e}")


def load_game():
    # Load player progress from json file
    if not os.path.exists(SAVE_FILE):
        print("No save file found.")
        return None, 0

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        pdata = data["player"]
        cls_name = pdata["cls"]
        if cls_name not in CLASS_MAP:
            print("Invalid class in save file.")
            return None, 0

        player = CLASS_MAP[cls_name](pdata["name"])
        player.level = pdata["level"]
        player.exp = pdata["exp"]
        player.max_hp = pdata["max_hp"]
        player.hp = pdata["hp"]
        player.max_mana = pdata["max_mana"]
        player.mana = pdata["mana"]
        player.attack = pdata["attack"]
        player.defence = pdata["defence"]
        player.gold = pdata["gold"]
        player.crit_chance = pdata["crit_chance"]
        player.crit_damage = pdata["crit_damage"]
        player.weapon = weapon_pool.get(pdata.get("weapon"))
        player.armour = armor_pool.get(pdata.get("armour"))
        player.potions = pdata.get("potions", {})
        player.inventory = [
            item for item in (_deserialize_item(e) for e in pdata.get("inventory", []))
            if item is not None
        ]
        player.boss_defeated = pdata.get("boss_defeated", 0)
        player.enemies_defeated = pdata.get("enemies_defeated", 0)

        print("Game loaded!")
        return player, data.get("elapsed_time", 0)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        print(f"Failed to load save file: {e}")
        return None, 0
