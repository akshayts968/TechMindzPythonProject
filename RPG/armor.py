# Rarity tiers: [color, stat multiplier, crit resistance]
armor_dict = {
    "common": ["White", 1.0, 0],
    "uncommon": ["Green", 1.1, 2],
    "rare": ["Blue", 1.3, 5],
    "super_rare": ["Purple", 1.5, 8],
    "epic": ["Orange", 1.8, 12],
    "mythical": ["Red", 2.2, 18],
    "legendary": ["Gold", 2.8, 25],
}


class Armor:
    # Armor piece with defense, HP, and mana bonuses
    def __init__(self, name, rank, base_defense, base_hp, base_mana, price, required_level):
        
        self.name = name
        self.rank = rank.lower()
        self.color = armor_dict[self.rank][0]
        multiplier = armor_dict[self.rank][1]
        self.defense_bonus = round(base_defense * multiplier)
        self.hp_bonus = round(base_hp * multiplier)
        self.mana_bonus = round(base_mana * multiplier)
        self.crit_resistance = armor_dict[self.rank][2]
        self.price = price
        self.required_level = required_level


# All armor sets in the game
armor_pool = {
    "Cloth Tunic": Armor("Cloth Tunic", "common", 3, 15, 10, 20, 1),
    "Leather Armor": Armor("Leather Armor", "common", 5, 25, 5, 35, 3),
    "Studded Leather": Armor("Studded Leather", "uncommon", 8, 40, 15, 75, 6),
    "Apprentice Robe": Armor("Apprentice Robe", "uncommon", 6, 30, 35, 80, 8),
    "Chainmail Set": Armor("Chainmail Set", "rare", 12, 65, 20, 180, 15),
    "Ranger Cloak": Armor("Ranger Cloak", "rare", 10, 55, 30, 170, 18),
    "Steel Plate": Armor("Steel Plate", "super_rare", 18, 100, 25, 480, 30),
    "Shadow Shroud": Armor("Shadow Shroud", "super_rare", 15, 85, 45, 500, 35),
    "Mithril Armor": Armor("Mithril Armor", "epic", 25, 150, 40, 1300, 50),
    "Arcane Vestments": Armor("Arcane Vestments", "epic", 20, 120, 90, 1400, 55),
    "Dragon Scale Armor": Armor("Dragon Scale Armor", "mythical", 35, 220, 60, 4200, 70),
    "Phoenix Mantle": Armor("Phoenix Mantle", "mythical", 30, 190, 120, 4500, 75),
    "Aegis of Eternity": Armor("Aegis of Eternity", "legendary", 48, 300, 100, 13000, 85),
    "Celestial Godplate": Armor("Celestial Godplate", "legendary", 52, 340, 150, 15000, 90),
}
