import random


class Boss:
    # Boss enemy with healing, crits, and a special attack every 3 turns
    def __init__(self, name, region, level, max_hp, attack, defence, skills, special_name, exp_reward, gold_reward):
        self.name = name
        self.region = region
        self.level = level
        self.max_hp = max_hp
        self.hp = max_hp
        self.attack = attack
        self.defence = defence
        self.skills = skills
        self.special_name = special_name
        self.exp_reward = exp_reward
        self.gold_reward = gold_reward
        self.turn_count = 0
        self.healed_once = False
        self.crit_chance = 15

    def take_turn(self, player, defending=False):
        # Boss turn: heal once when low, special every 3 turns, else random skill
        self.turn_count += 1

        if not self.healed_once and self.hp <= self.max_hp * 0.35:
            heal = round(self.max_hp * 0.25)
            self.hp = min(self.max_hp, self.hp + heal)
            self.healed_once = True
            print(f"{self.name} uses Regeneration and heals {heal} HP!")
            return

        if self.turn_count % 3 == 0:
            raw = self.attack * 2.0
            label = f"SPECIAL ATTACK: {self.special_name}"
        else:
            skill_name, mult = random.choice(self.skills)
            raw = self.attack * mult
            label = skill_name

        is_crit = random.randint(1, 100) <= self.crit_chance
        if is_crit:
            raw *= 1.5

        arm_def = player.armour.defense_bonus if player.armour else 0
        dmg = max(1, round(raw - (player.defence + arm_def) * 0.5))
        if defending:
            dmg = max(1, round(dmg * 0.5))
        player.hp = max(0, player.hp - dmg)
        crit_txt = " (CRITICAL HIT!)" if is_crit else ""
        def_txt = " (DEFENDED!)" if defending else ""
        print(f"{self.name} uses {label}{crit_txt}{def_txt} for {dmg} damage!")


# Bosses every 10 levels
boss_pool = {
    10: Boss("Goblin King", "Forest", 10, 450, 24, 12, [("Club Smash", 1.2), ("Goblin Rush", 1.4)], "Royal Earthquake", 300, 250),
    20: Boss("Forest Guardian", "Cave", 20, 850, 38, 20, [("Vine Whip", 1.2), ("Root Trap", 1.4)], "Nature's Wrath", 650, 500),
    30: Boss("Ancient Golem", "Desert", 30, 1400, 52, 32, [("Boulder Toss", 1.3), ("Sand Slam", 1.4)], "Tectonic Crush", 1100, 900),
    40: Boss("Vampire Lord", "Ruins", 40, 2000, 68, 36, [("Blood Fang", 1.3), ("Night Swarm", 1.5)], "Crimson Eclipse", 1700, 1400),
    50: Boss("Dragon Rider", "Castle", 50, 2800, 85, 44, [("Lance Charge", 1.3), ("Fire Breath", 1.5)], "Skyfall Inferno", 2500, 2100),
    60: Boss("Demon General", "Volcano", 60, 3700, 105, 52, [("Hell Slash", 1.3), ("Magma Wave", 1.5)], "Infernal Judgment", 3400, 3000),
    70: Boss("Ice Titan", "Frozen Mountain", 70, 4800, 125, 62, [("Frost Hammer", 1.3), ("Blizzard", 1.5)], "Absolute Zero", 4500, 4200),
    80: Boss("Shadow Emperor", "Sky Temple", 80, 6200, 150, 72, [("Void Cut", 1.4), ("Dark Pulse", 1.6)], "Eternal Darkness", 6000, 5800),
    90: Boss("Celestial Dragon", "Demon Realm", 90, 8000, 178, 84, [("Starfire", 1.4), ("Wing Tempest", 1.6)], "Supernova Roar", 8000, 8000),
    100: Boss("Ancient Demon King", "Demon Realm", 100, 12000, 215, 98, [("Doom Cleave", 1.5), ("Soul Rend", 1.7)], "Apocalypse", 15000, 20000),
}