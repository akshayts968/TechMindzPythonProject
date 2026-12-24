import pickle
import os

SAVE_FILE = "savegame.pkl"


def save_game(player, elapsed_time):
    with open(SAVE_FILE, "wb") as f:
        pickle.dump({"player": player, "elapsed_time": elapsed_time}, f)
    print("Game saved!")


def load_game():
    if not os.path.exists(SAVE_FILE):
        print("No save file found.")
        return None, 0
    with open(SAVE_FILE, "rb") as f:
        data = pickle.load(f)
    print("Game loaded!")
    return data["player"], data["elapsed_time"]