import random
from weapon import weapon_pool
from armor import armor_pool
from inventory import Item

# Drop chances by rarity (%)
DROP_CHANCES = [
    ("legendary", 0.1),
    ("mythical", 0.9),
    ("epic", 3.0),
    ("super_rare", 6.0),
    ("rare", 15.0),
    ("uncommon", 25.0),
    ("common", 50.0),
]

material_pool = [
    Item("Goblin Fang", "material", 10),
    Item("Iron Ore", "material", 20),
    Item("Wolf Pelt", "material", 15),
    Item("Magic Essence", "material", 45),
    Item("Dragon Scale", "material", 120),
]


def roll_rarity(guaranteed_rare_plus=False):
    # Pick a random rarity tier (bosses always drop Rare or better)
    if guaranteed_rare_plus:
        pool = [("legendary", 1), ("mythical", 4), ("epic", 15), ("super_rare", 30), ("rare", 50)]
        total = sum(w for _, w in pool)
        roll = random.uniform(0, total)
        acc = 0
        for rank, w in pool:
            acc += w
            if roll <= acc:
                return rank
        return "rare"

    roll = random.uniform(0, 100)
    acc = 0
    for rank, chance in DROP_CHANCES:
        acc += chance
        if roll <= acc:
            return rank
    return "common"


def generate_loot(player, is_boss=False):
    # Drop random gear and materials after winning a fight
    drops = []
    if is_boss or random.random() < 0.7:
        rank = roll_rarity(guaranteed_rare_plus=is_boss)
        gear_pool = [g for g in list(weapon_pool.values()) + list(armor_pool.values()) if g.rank == rank]
        if gear_pool:
            item = random.choice(gear_pool)
            player.inventory.append(item)
            drops.append(f"{item.name} [{rank}]")

    if random.random() < 0.5 or is_boss:
        mat = random.choice(material_pool)
        player.inventory.append(mat)
        drops.append(mat.name)

    return drops