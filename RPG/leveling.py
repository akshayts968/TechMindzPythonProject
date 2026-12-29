MAX_LEVEL = 100


def exp_needed(level):
    # EXP needed to reach the next level
    return level * 100


def gain_exp(player, amount):
    # Add EXP and level up until the current boss cap is hit
    level_cap = (player.boss_defeated + 1) * 10
    if level_cap > MAX_LEVEL:
        level_cap = MAX_LEVEL

    player.exp += amount
    print(f"+{amount} EXP")

    while player.exp >= exp_needed(player.level):
        if player.level >= MAX_LEVEL:
            player.exp = 0
            print("Maximum Level (100) reached!")
            break
        if player.level >= level_cap:
            print(f"Level cap ({level_cap}) reached! Defeat the region boss to unlock further leveling.")
            break

        player.exp -= exp_needed(player.level)
        player.level += 1
        player.max_hp += 15
        player.max_mana += 10
        player.attack += 3
        player.defence += 2
        player.hp = player.max_hp
        player.mana = player.max_mana
        print(f"LEVEL UP! You are now Level {player.level} (+15 HP, +10 Mana, +3 ATK, +2 DEF)")

        if player.level % 5 == 0:
            player.crit_chance += 2
            print("Milestone Bonus (Every 5 Levels): +2% Crit Chance!")

        if player.level % 10 == 0:
            print(f"Boss Alert! A Region Boss awaits at Level {player.level}!")