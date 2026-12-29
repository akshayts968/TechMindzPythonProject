class Potion:
    # Potion for healing, mana, or temporary buffs
    def __init__(self, name, price, hp_restore=0, mana_restore=0, buff_stat=None, buff_amount=0, duration=0):
        self.name = name
        self.category = "potion"
        self.price = price
        self.hp_restore = hp_restore
        self.mana_restore = mana_restore
        self.buff_stat = buff_stat
        self.buff_amount = buff_amount
        self.duration = duration


# All potions in the game
potion_pool = {
    "Small Health Potion": Potion("Small Health Potion", 15, hp_restore=50),
    "Medium Health Potion": Potion("Medium Health Potion", 30, hp_restore=100),
    "Large Health Potion": Potion("Large Health Potion", 65, hp_restore=250),
    "Giant Health Potion": Potion("Giant Health Potion", 120, hp_restore=500),
    "Ultimate Health Potion": Potion("Ultimate Health Potion", 250, hp_restore="full"),
    "Small Mana Potion": Potion("Small Mana Potion", 15, mana_restore=30),
    "Medium Mana Potion": Potion("Medium Mana Potion", 30, mana_restore=75),
    "Large Mana Potion": Potion("Large Mana Potion", 65, mana_restore=150),
    "Giant Mana Potion": Potion("Giant Mana Potion", 120, mana_restore=300),
    "Ultimate Mana Potion": Potion("Ultimate Mana Potion", 250, mana_restore="full"),
    "Small Elixir": Potion("Small Elixir", 30, hp_restore=50, mana_restore=30),
    "Medium Elixir": Potion("Medium Elixir", 60, hp_restore=120, mana_restore=75),
    "Supreme Elixir": Potion("Supreme Elixir", 400, hp_restore="full", mana_restore="full"),
    "Strength Potion": Potion("Strength Potion", 80, buff_stat="attack", buff_amount=15, duration=3),
    "Defense Potion": Potion("Defense Potion", 80, buff_stat="defence", buff_amount=12, duration=3),
    "Crit Potion": Potion("Crit Potion", 100, buff_stat="crit_chance", buff_amount=20, duration=3),
}