# Regions in unlock order
REGIONS = [
    "Village",
    "Forest",
    "Cave",
    "Desert",
    "Ruins",
    "Castle",
    "Volcano",
    "Frozen Mountain",
    "Sky Temple",
    "Demon Realm",
]


def get_unlocked_regions(player):
    # Village and Forest start unlocked, each boss unlocks the next region
    count = min(len(REGIONS), 2 + player.boss_defeated)
    return REGIONS[:count]


def choose_region(player):
    # Show world map and let player pick an unlocked region
    unlocked = get_unlocked_regions(player)
    print("\n=== WORLD MAP ===")
    for i, region in enumerate(REGIONS, 1):
        status = "Unlocked" if region in unlocked else "Locked (Defeat previous boss)"
        print(f"  {i}. {region} [{status}]")

    choice = input("Select region # (0 back): ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(REGIONS)):
        return None

    selected = REGIONS[int(choice) - 1]
    if selected not in unlocked:
        print(f"{selected} is locked!")
        return None
    return selected