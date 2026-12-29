class Enemy:
    # Enemy template that scales up based on player level
    def __init__(self, name, region, min_lvl, max_lvl, base_hp, base_atk, base_def, base_exp, base_gold):
        self.name = name
        self.region = region
        self.min_lvl = min_lvl
        self.max_lvl = max_lvl
        self.base_hp = base_hp
        self.base_atk = base_atk
        self.base_def = base_def
        self.base_exp = base_exp
        self.base_gold = base_gold
        self.level = min_lvl
        self.max_hp = base_hp
        self.hp = base_hp
        self.attack = base_atk
        self.defence = base_def
        self.exp_reward = base_exp
        self.gold_reward = base_gold

    def scale_to_level(self, player_level):
        # Adjust enemy HP, attack, defense, and rewards for the player's level
        self.level = max(self.min_lvl, min(self.max_lvl, player_level))
        factor = 1 + (self.level - 1) * 0.12
        self.max_hp = round(self.base_hp * factor)
        self.hp = self.max_hp
        self.attack = round(self.base_atk * factor)
        self.defence = round(self.base_def * factor)
        self.exp_reward = round(self.base_exp * factor)
        self.gold_reward = round(self.base_gold * factor)
        return self


# Enemies grouped by region and level range
enemy_pool = {
    "Goblin": Enemy("Goblin", "Forest", 1, 10, 45, 8, 3, 25, 12),
    "Wolf": Enemy("Wolf", "Forest", 1, 10, 40, 10, 2, 22, 10),
    "Slime": Enemy("Slime", "Forest", 1, 10, 35, 6, 4, 18, 8),
    "Zombie": Enemy("Zombie", "Forest", 1, 10, 60, 9, 5, 28, 14),
    "Skeleton": Enemy("Skeleton", "Forest", 1, 10, 50, 11, 4, 30, 15),
    "Orc": Enemy("Orc", "Cave", 11, 20, 75, 14, 7, 45, 24),
    "Bandit": Enemy("Bandit", "Cave", 11, 20, 65, 15, 6, 42, 28),
    "Troll": Enemy("Troll", "Cave", 11, 20, 95, 13, 9, 52, 30),
    "Dark Archer": Enemy("Dark Archer", "Cave", 11, 20, 60, 17, 5, 48, 26),
    "Giant Spider": Enemy("Giant Spider", "Cave", 11, 20, 70, 16, 6, 46, 22),
    "Vampire": Enemy("Vampire", "Desert", 21, 30, 90, 20, 8, 65, 40),
    "Werewolf": Enemy("Werewolf", "Desert", 21, 30, 100, 22, 9, 70, 42),
    "Sand Scorpion": Enemy("Sand Scorpion", "Desert", 21, 30, 85, 21, 12, 62, 38),
    "Necromancer": Enemy("Necromancer", "Ruins", 31, 40, 110, 26, 10, 85, 55),
    "Cursed Knight": Enemy("Cursed Knight", "Ruins", 31, 40, 130, 24, 15, 90, 60),
    "Mummy": Enemy("Mummy", "Ruins", 31, 40, 120, 22, 14, 80, 52),
    "Royal Guard": Enemy("Royal Guard", "Castle", 41, 50, 145, 28, 18, 110, 75),
    "Dark Mage": Enemy("Dark Mage", "Castle", 41, 50, 125, 32, 12, 115, 78),
    "Gargoyle": Enemy("Gargoyle", "Castle", 41, 50, 155, 29, 20, 120, 82),
    "Fire Demon": Enemy("Fire Demon", "Volcano", 51, 60, 175, 36, 18, 140, 95),
    "Lava Golem": Enemy("Lava Golem", "Volcano", 51, 60, 200, 32, 24, 150, 105),
    "Ice Golem": Enemy("Ice Golem", "Frozen Mountain", 61, 70, 220, 38, 26, 170, 120),
    "Frost Giant": Enemy("Frost Giant", "Frozen Mountain", 61, 70, 240, 42, 24, 180, 130),
    "Sky Knight": Enemy("Sky Knight", "Sky Temple", 71, 80, 260, 46, 28, 210, 155),
    "Storm Elemental": Enemy("Storm Elemental", "Sky Temple", 71, 80, 245, 50, 22, 220, 165),
    "Hell Hound": Enemy("Hell Hound", "Demon Realm", 81, 100, 280, 56, 28, 260, 190),
    "Abyssal Knight": Enemy("Abyssal Knight", "Demon Realm", 81, 100, 320, 60, 34, 290, 220),
    "Void Fiend": Enemy("Void Fiend", "Demon Realm", 81, 100, 300, 64, 30, 310, 240),
}