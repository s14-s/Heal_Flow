import json
import os

STATS_FILE = "stats.json"


def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE) as f:
            return json.load(f)

    return {
        "recoveries": 0,
        "failures": 0
    }


def save_stats(stats):
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=4)