class Skill:
    # Class skill with mana cost, damage multiplier, and optional effect
    def __init__(self, name, owner_class, mana_cost, damage_multiplier, effect=None, effect_chance=0, duration=0):
        self.name = name
        self.owner_class = owner_class
        self.mana_cost = mana_cost
        self.damage_multiplier = damage_multiplier
        self.effect = effect
        self.effect_chance = effect_chance
        self.duration = duration


# Skills for each class
skill_pool = {
    "Warrior": [
        Skill("Slash", "Warrior", 8, 1.3),
        Skill("Shield Bash", "Warrior", 15, 1.1, effect="stun", effect_chance=35, duration=1),
        Skill("Rage", "Warrior", 20, 0.0, effect="buff_attack", effect_chance=100, duration=3),
        Skill("Earthquake", "Warrior", 35, 2.5, effect="stun", effect_chance=20, duration=1),
    ],
    "Mage": [
        Skill("Fireball", "Mage", 12, 1.5, effect="burn", effect_chance=30, duration=2),
        Skill("Ice Blast", "Mage", 20, 1.4, effect="freeze", effect_chance=35, duration=1),
        Skill("Thunder Strike", "Mage", 30, 2.0, effect="stun", effect_chance=30, duration=1),
        Skill("Meteor", "Mage", 50, 3.0, effect="burn", effect_chance=50, duration=3),
    ],
    "Archer": [
        Skill("Multi Shot", "Archer", 10, 1.4),
        Skill("Poison Arrow", "Archer", 16, 1.2, effect="poison", effect_chance=60, duration=3),
        Skill("Explosive Arrow", "Archer", 26, 2.1, effect="burn", effect_chance=25, duration=2),
        Skill("Sniper Shot", "Archer", 38, 2.6, effect="crit_boost", effect_chance=100, duration=1),
    ],
    "Assassin": [
        Skill("Backstab", "Assassin", 10, 1.6, effect="crit_boost", effect_chance=40, duration=1),
        Skill("Smoke Bomb", "Assassin", 18, 0.0, effect="evade", effect_chance=100, duration=2),
        Skill("Shadow Strike", "Assassin", 28, 2.2, effect="crit_boost", effect_chance=60, duration=2),
        Skill("Instant Kill", "Assassin", 45, 1.5, effect="instant_kill", effect_chance=8, duration=0),
    ],
}