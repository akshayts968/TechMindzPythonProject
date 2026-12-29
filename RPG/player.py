class Player:
    # Base player class with default stats and inventory
    def __init__(self):
        self.name = None
        self.cls = None
        self.level = 1
        self.exp = 0
        self.max_hp = 100
        self.hp = self.max_hp
        self.max_mana = 50
        self.mana = self.max_mana
        self.attack = 10
        self.defence = 10
        self.gold = 50
        self.crit_chance = 5        # Whole percentage (5 = 5%) to match Weapon/Armor crit_bonus
        self.crit_damage = 1.5
        self.weapon = None
        self.armour = None
        self.potions = {}           # Dictionary mapping potion name -> quantity
        self.inventory = []
        self.boss_defeated = 0
        self.enemies_defeated = 0


class Warrior(Player):
    # Tanky melee class with high HP and defense
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.cls = "Warrior"
        self.max_hp = 160
        self.hp = self.max_hp
        self.max_mana = 30
        self.mana = self.max_mana
        self.attack = 18
        self.defence = 16
        self.crit_chance = 5


class Mage(Player):
    # Magic class with high mana and attack
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.cls = "Mage"
        self.max_hp = 110
        self.hp = self.max_hp
        self.max_mana = 120
        self.mana = self.max_mana
        self.attack = 22
        self.defence = 8
        self.crit_chance = 10


class Archer(Player):
    # Balanced class with high crit chance
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.cls = "Archer"
        self.max_hp = 120
        self.hp = self.max_hp
        self.max_mana = 70
        self.mana = self.max_mana
        self.attack = 15
        self.defence = 11
        self.crit_chance = 18


class Assassin(Player):
    # Fast attacker with low HP and very high crit chance
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.cls = "Assassin"
        self.max_hp = 95
        self.hp = self.max_hp
        self.max_mana = 65
        self.mana = self.max_mana
        self.attack = 20
        self.defence = 7
        self.crit_chance = 25