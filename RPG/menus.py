import time


def main_menu():
    # Print main menu and get player choice
    print("=========================")
    print("LEGENDS OF THE FORGOTTEN REALM")
    print("=========================")
    print("1. New Game")
    print("2. Continue")
    print("3. Instructions")
    print("4. Exit")
    return input("> ").strip()


def game_over_menu():
    # Print game over menu and get player choice
    print("==================")
    print("GAME OVER")
    print("==================")
    print("1. Retry")
    print("2. Load Save")
    print("3. Exit")
    return input("> ").strip()


def victory_screen(player, start_time):
    # Show final stats and score after beating the Ancient Demon King
    elapsed = int(time.time() - start_time)
    mins, secs = divmod(elapsed, 60)

    rare_ranks = {"rare", "super_rare", "epic", "mythical", "legendary"}
    weapons_collected = sum(1 for item in player.inventory if hasattr(item, "damage")) + (1 if player.weapon else 0)
    rare_items_found = sum(1 for item in player.inventory if getattr(item, "rank", None) in rare_ranks)
    final_score = (
        player.level * 100
        + player.gold
        + player.boss_defeated * 1000
        + player.enemies_defeated * 50
        + rare_items_found * 250
    )

    print("\n=========================")
    print("        VICTORY!         ")
    print("=========================")
    print(f"Player Name     : {player.name}")
    print(f"Final Level     : {player.level}")
    print(f"Total Gold      : {player.gold}")
    print(f"Bosses Defeated : {player.boss_defeated}")
    print(f"Enemies Defeated: {player.enemies_defeated}")
    print(f"Weapons Collected: {weapons_collected}")
    print(f"Rare Items Found: {rare_items_found}")
    print(f"Total Play Time : {mins}m {secs}s")
    print(f"Final Score     : {final_score}")
    print("=========================")