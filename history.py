
# ==========================================
# HISTORY.PY  (stretch feature)
# Keeps every round of checks in history.json
# and works out availability % for each target.
# ==========================================

# ==========================================
# BLOCK 1: IMPORT LIBRARIES AND PROJECT FILES
# ==========================================

import json
from datetime import datetime
from pathlib import Path

from tabulate import tabulate

from models import Result


# ==========================================
# BLOCK 2: LOAD HISTORY FROM JSON
# ==========================================

def load_history(history_path="history.json"):
    """Return the list of saved rounds. A missing or broken file gives []."""

    path = Path(history_path)

    if not path.exists():
        return []

    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)

    except (json.JSONDecodeError, OSError):
        # A broken history file must not crash the monitor: start again.
        return []

    if not isinstance(data, list):
        return []

    return data


# ==========================================
# BLOCK 3: ADD ONE ROUND OF RESULTS
# ==========================================

def result_to_dict(result: Result):
    """Turn one Result object into a plain dict that JSON can store."""

    return {
        "name": result.target.name,
        "url": result.target.url,
        "status": result.status,
        "code": result.code,
        "elapsed_ms": result.elapsed_ms,
    }


def add_round(history, results_list):
    """Append one round (time + all results) to the history list."""

    history.append({
        "time": datetime.now().isoformat(timespec="seconds"),
        "results": [result_to_dict(result) for result in results_list],
    })

    return history


# ==========================================
# BLOCK 4: SAVE HISTORY TO JSON
# ==========================================

def save_history(history, history_path="history.json"):
    """Write the whole history list back to the JSON file."""

    with open(history_path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


# ==========================================
# BLOCK 5: CALCULATE AVAILABILITY
# ==========================================

def calculate_availability(history):
    """Return {name: {"checks", "up", "slow", "down", "availability"}}.

    Availability % = (UP + SLOW) / all checks * 100.
    SLOW counts as available: the site answered, only slowly.
    """

    stats = {}

    for round_data in history:

        for item in round_data.get("results", []):

            name = item.get("name", "?")

            if name not in stats:
                stats[name] = {"checks": 0, "up": 0, "slow": 0, "down": 0}

            stats[name]["checks"] += 1

            if item.get("status") == "UP":
                stats[name]["up"] += 1
            elif item.get("status") == "SLOW":
                stats[name]["slow"] += 1
            else:
                stats[name]["down"] += 1

    for name in stats:
        s = stats[name]
        s["availability"] = round((s["up"] + s["slow"]) / s["checks"] * 100, 1)

    return stats


# ==========================================
# BLOCK 6: DISPLAY AVAILABILITY TABLE
# ==========================================

def print_availability(stats):
    """Print the availability table in the same grid style as report.py."""

    if not stats:
        print("No history yet.")
        return

    headers = ["Name", "Checks", "UP", "SLOW", "DOWN", "Availability %"]

    rows = []

    for name, s in stats.items():
        rows.append([name, s["checks"], s["up"], s["slow"], s["down"],
                     f"{s['availability']:.1f}%"])

    print(tabulate(rows, headers=headers, tablefmt="grid"))


# ==========================================
# END OF HISTORY.PY
# ==========================================
