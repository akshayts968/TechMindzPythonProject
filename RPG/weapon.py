# Rarity tiers: [color, damage multiplier, crit bonus]
weapon_dict = {
    "common": ["White", 1.0, 0],
    "uncommon": ["Green", 1.1, 2],
    "rare": ["Blue", 1.3, 5],
    "super_rare": ["Purple", 1.5, 8],
    "epic": ["Orange", 1.8, 12],
    "mythical": ["Red", 2.2, 18],
    "legendary": ["Gold", 2.8, 25],
}


class Weapon:
    # Weapon item with damage scaled by rarity
    def __init__(self, name, rank, base_damage, price, required_level):
        self.rank = rank.lower()
        self.name = name
        self.base_damage = base_damage
        self.price = price
        self.required_level = required_level
        self.color = weapon_dict[self.rank][0]
        self.damage = round(base_damage * weapon_dict[self.rank][1])
        self.crit_bonus = weapon_dict[self.rank][2]


# All weapons in the game
weapon_pool = {
    "Wooden Sword": Weapon("Wooden Sword", "common", 10, 20, 1),
    "Rusty Axe": Weapon("Rusty Axe", "common", 12, 25, 2),
    "Training Bow": Weapon("Training Bow", "common", 9, 20, 1),
    "Bronze Sword": Weapon("Bronze Sword", "uncommon", 15, 60, 5),
    "Iron Dagger": Weapon("Iron Dagger", "uncommon", 13, 55, 6),
    "Hunter's Bow": Weapon("Hunter's Bow", "uncommon", 14, 65, 7),
    "Iron Sword": Weapon("Iron Sword", "rare", 20, 150, 15),
    "Long Bow": Weapon("Long Bow", "rare", 22, 170, 18),
    "Steel Axe": Weapon("Steel Axe", "rare", 24, 180, 20),
    "Crystal Blade": Weapon("Crystal Blade", "super_rare", 32, 450, 30),
    "Shadow Dagger": Weapon("Shadow Dagger", "super_rare", 30, 420, 35),
    "Lightning Bow": Weapon("Lightning Bow", "super_rare", 34, 500, 40),
    "Flame Sword": Weapon("Flame Sword", "epic", 45, 1200, 50),
    "Ice Spear": Weapon("Ice Spear", "epic", 48, 1350, 55),
    "Thunder Hammer": Weapon("Thunder Hammer", "epic", 52, 1500, 60),
    "Phoenix Blade": Weapon("Phoenix Blade", "mythical", 65, 4000, 70),
    "Demon Slayer": Weapon("Demon Slayer", "mythical", 70, 4500, 75),
    "Celestial Staff": Weapon("Celestial Staff", "mythical", 68, 4200, 80),
    "Dragon King's Sword": Weapon("Dragon King's Sword", "legendary", 85, 12000, 85),
    "Blade of Eternity": Weapon("Blade of Eternity", "legendary", 95, 15000, 90),
    "Bow of the Gods": Weapon("Bow of the Gods", "legendary", 90, 14000, 90),
}