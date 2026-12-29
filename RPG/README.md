# Legends of the Forgotten Realm

A command-line turn-based RPG built in Python.

## Requirements
- Python 3.8 or higher
- Standard library only (`random`, `json`, `time`, `copy`, `os`)

## How to Run
1. Open a terminal in the `RPG` folder:
   ```bash
   cd RPG
   ```
2. Start the game:
   ```bash
   python main.py
   ```

## Gameplay Overview
- **Character Creation:** Enter your hero's name and choose one of four classes (`Warrior`, `Mage`, `Archer`, `Assassin`), each with distinct base stats and 4 unique skills.
- **Turn-Based Combat:** Choose from 8 actions each turn: `Attack`, `Skills`, `Heal`, `Use Potion`, `Defend` (50% damage reduction), `Inventory`, `View Stats`, or `Run`.
- **Gear & Potions:** Collect or buy 21 weapons across 7 rarity tiers, 14 armor sets, and 16 health, mana, mixed, and buff potions.
- **Progression & Bosses:** Level up to 100 by defeating enemies. Every 10 levels, defeat the region boss to unlock the next region on the World Map until you defeat the Ancient Demon King.
- **Save & Load:** Progress is saved to and loaded from `savegame.json`.
