import copy
import random
import time
from player import Warrior, Mage, Archer, Assassin
from weapon import weapon_pool
from armor import armor_pool
from potions import potion_pool
from enemies import enemy_pool
from bosses import boss_pool
from inventory import show_inventory
from shop import village_shop
from world_map import choose_region
from combat import battle
from menus import main_menu, game_over_menu, victory_screen
from save_load import save_game, load_game


def create_player():
    # Ask for player name, pick class, and give starter items
    name = ""
    while not name:
        name = input("Enter Player Name: ").strip()
        if not name:
            print("Player name cannot be empty.")
    class_map = {"1": Warrior, "2": Mage, "3": Archer, "4": Assassin}
    while True:
        choice = input("Choose Class:\n1. Warrior\n2. Mage\n3. Archer\n4. Assassin\n> ").strip()
        if choice in class_map:
            player = class_map[choice](name)
            break
        print("Invalid selection.")
    player.weapon = weapon_pool["Wooden Sword"]
    player.armour = armor_pool["Cloth Tunic"]
    player.potions["Small Health Potion"] = 3
    player.potions["Small Mana Potion"] = 2
    return player


def game_loop(player, start_time):
    # Main game loop after starting or loading a game
    while True:
        print(f"\n=== {player.name} | Lv.{player.level} {player.cls} | HP {player.hp}/{player.max_hp} | Mana {player.mana}/{player.max_mana} | Gold {player.gold} ===")
        action = input("1.Explore / World Map  2.Village Shop  3.Inventory  4.Save Game  5.Quit\n> ").strip()

        if action == "1":
            region = choose_region(player)
            if not region:
                continue
            if region == "Village":
                village_shop(player, potion_pool)
                continue

            next_boss_level = (player.boss_defeated + 1) * 10
            if player.level >= next_boss_level and next_boss_level in boss_pool:
                boss = copy.deepcopy(boss_pool[next_boss_level])
                if boss.region == region:
                    fight = input(f"Challenge Boss {boss.name} (Lv.{boss.level})? (y/n): ").strip().lower()
                    if fight == "y":
                        result = battle(player, boss, potion_pool, is_boss=True)
                        if result == "lose":
                            return "game_over"
                        if result == "win" and boss.level == 100:
                            victory_screen(player, start_time)
                            return "victory"
                        continue

            candidates = [e for e in enemy_pool.values() if e.region == region]
            if not candidates:
                print("No enemies here.")
                continue
            enemy = copy.deepcopy(random.choice(candidates)).scale_to_level(player.level)
            result = battle(player, enemy, potion_pool, is_boss=False)
            if result == "lose":
                return "game_over"

        elif action == "2":
            village_shop(player, potion_pool)
        elif action == "3":
            show_inventory(player, potion_pool)
        elif action == "4":
            save_game(player, time.time() - start_time)
        elif action == "5":
            return "exit"


def run():
    # Start menu and game over handling
    while True:
        choice = main_menu()
        if choice == "1":
            player = create_player()
            start_time = time.time()
        elif choice == "2":
            player, elapsed = load_game()
            if not player:
                continue
            start_time = time.time() - elapsed
        elif choice == "3":
            print("\nDefeat enemies to level up, buy gear at the Village Shop, and defeat each region's boss to unlock the next region!")
            continue
        elif choice == "4":
            break
        else:
            continue

        while True:
            status = game_loop(player, start_time)
            if status != "game_over":
                break
            while True:
                gchoice = game_over_menu()
                if gchoice == "1":
                    player = create_player()
                    start_time = time.time()
                    break
                elif gchoice == "2":
                    loaded_player, elapsed = load_game()
                    if loaded_player:
                        player = loaded_player
                        start_time = time.time() - elapsed
                        break
                elif gchoice == "3":
                    return
                else:
                    print("Invalid choice.")


if __name__ == "__main__":
    run()