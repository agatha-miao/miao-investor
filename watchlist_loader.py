import json


def load_watchlist(filepath: str = "config/watchlist.json") -> list[dict]:
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    return [item for item in data if item.get("enabled", True)]