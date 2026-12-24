import random
from skill import skill_pool
from inventory import use_potion
from loot import generate_loot
from leveling import gain_exp


def battle(player, enemy, potion_pool, is_boss=False):
    active_buffs = {}
    enemy_effects = {}
    print(f"\n=== BATTLE: {player.name} vs {enemy.name} ===")

    while player.hp > 0 and enemy.hp > 0:
        print(f"\n{player.name} HP: {player.hp}/{player.max_hp} | Mana: {player.mana}/{player.max_mana}")
        print(f"{enemy.name} HP: {enemy.hp}/{enemy.max_hp}")
        choice = input("1.Attack  2.Skill  3.Potion  4.Run\n> ").strip()

        atk_bonus = active_buffs["attack"]["amount"] if "attack" in active_buffs else 0
        def_bonus = active_buffs["defence"]["amount"] if "defence" in active_buffs else 0
        crit_bonus = active_buffs["crit_chance"]["amount"] if "crit_chance" in active_buffs else 0
        wpn_dmg, wpn_crit = (player.weapon.damage, player.weapon.crit_bonus) if player.weapon else (0, 0)
        arm_def = player.armour.defense_bonus if player.armour else 0

        if choice == "1":
            raw = player.attack + wpn_dmg + atk_bonus
            is_crit = random.randint(1, 100) <= (player.crit_chance + wpn_crit + crit_bonus)
            if is_crit:
                raw *= player.crit_damage
            dmg = max(1, round(raw - enemy.defence * 0.5))
            enemy.hp = max(0, enemy.hp - dmg)
            print(f"You strike {enemy.name} for {dmg} damage!" + (" (CRITICAL!)" if is_crit else ""))

        elif choice == "2":
            skills = skill_pool[player.cls]
            for i, s in enumerate(skills, 1):
                print(f"  {i}. {s.name} ({s.mana_cost} Mana)")
            idx = input("Skill #: ").strip()
            if not idx.isdigit() or not (1 <= int(idx) <= len(skills)):
                print("Invalid skill.")
                continue
            skill = skills[int(idx) - 1]
            if player.mana < skill.mana_cost:
                print("Not enough mana!")
                continue
            player.mana -= skill.mana_cost

            if skill.damage_multiplier > 0:
                raw = (player.attack + wpn_dmg + atk_bonus) * skill.damage_multiplier
                extra_crit = 25 if skill.effect == "crit_boost" else 0
                is_crit = random.randint(1, 100) <= (player.crit_chance + wpn_crit + crit_bonus + extra_crit)
                if is_crit:
                    raw *= player.crit_damage
                dmg = max(1, round(raw - enemy.defence * 0.5))
                enemy.hp = max(0, enemy.hp - dmg)
                print(f"You used {skill.name} for {dmg} damage!" + (" (CRITICAL!)" if is_crit else ""))
            else:
                print(f"You used {skill.name}!")

            if skill.effect and random.randint(1, 100) <= skill.effect_chance:
                if skill.effect == "instant_kill" and not is_boss:
                    enemy.hp = 0
                    print(f"INSTANT KILL! {enemy.name} is defeated!")
                elif skill.effect == "buff_attack":
                    active_buffs["attack"] = {"amount": round(player.attack * 0.3), "turns": skill.duration}
                    print("Attack boosted!")
                elif skill.effect == "evade":
                    active_buffs["evade"] = {"amount": 1, "turns": skill.duration}
                    print("Evasion increased!")
                elif skill.effect in ("stun", "freeze", "burn", "poison"):
                    enemy_effects[skill.effect] = skill.duration
                    print(f"{enemy.name} is afflicted with {skill.effect}!")

        elif choice == "3":
            if not player.potions:
                print("No potions!")
                continue
            pnames = list(player.potions.keys())
            for i, n in enumerate(pnames, 1):
                print(f"  {i}. {n} x{player.potions[n]}")
            idx = input("Potion #: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(pnames):
                use_potion(player, pnames[int(idx) - 1], potion_pool, active_buffs)
            else:
                continue

        elif choice == "4":
            if is_boss:
                print("You cannot run from a boss!")
                continue
            if random.random() < 0.5:
                print("You escaped!")
                return "fled"
            print("Failed to escape!")
        else:
            continue

        if enemy.hp > 0:
            for dot in ("burn", "poison"):
                if dot in enemy_effects:
                    dot_dmg = max(1, round(enemy.max_hp * 0.08))
                    enemy.hp = max(0, enemy.hp - dot_dmg)
                    print(f"{enemy.name} takes {dot_dmg} {dot} damage!")
                    enemy_effects[dot] -= 1
                    if enemy_effects[dot] <= 0:
                        del enemy_effects[dot]

        if enemy.hp <= 0:
            print(f"\nVictory! Defeated {enemy.name}!")
            player.gold += enemy.gold_reward
            print(f"+{enemy.gold_reward} Gold")
            gain_exp(player, enemy.exp_reward)
            drops = generate_loot(player, is_boss=is_boss)
            if drops:
                print("Loot dropped: " + ", ".join(drops))
            if is_boss:
                player.boss_defeated += 1
            else:
                player.enemies_defeated += 1
            return "win"

        if "stun" in enemy_effects or "freeze" in enemy_effects:
            print(f"{enemy.name} is unable to move!")
            for cc in ("stun", "freeze"):
                if cc in enemy_effects:
                    enemy_effects[cc] -= 1
                    if enemy_effects[cc] <= 0:
                        del enemy_effects[cc]
        elif "evade" in active_buffs:
            print(f"You dodged {enemy.name}'s attack!")
        else:
            if is_boss:
                enemy.take_turn(player)
            else:
                dmg = max(1, round(enemy.attack - (player.defence + arm_def + def_bonus) * 0.5))
                player.hp = max(0, player.hp - dmg)
                print(f"{enemy.name} attacks you for {dmg} damage!")

        for stat in list(active_buffs.keys()):
            active_buffs[stat]["turns"] -= 1
            if active_buffs[stat]["turns"] <= 0:
                del active_buffs[stat]

    return "lose"