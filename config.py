
"""Configuration loader for monitoring targets."""

# Fixed Python Keywords: import
import json
import logging
from pathlib import Path

from models import Target

logger = logging.getLogger(__name__)


def load_targets(config_path: str | Path = "targets.json"):

    """Read targets from a JSON file and return a list of Target objects."""

    # Fixed Python Special Name: __file__
    # Fixed Path Method: resolve()
    # Fixed Path Attribute: parent
    path = Path(__file__).resolve().parent / config_path

    try:
        with open(path, encoding="utf-8") as f:
            raw_items = json.load(f)

    except FileNotFoundError:
        logger.error("Config file not found: %s", path)
        return []

    except json.JSONDecodeError as error:
        logger.error("Invalid JSON in %s: %s", path, error)
        return []

    targets: list[Target] = []

    for item in raw_items:
        if "name" not in item or "url" not in item:
            logger.warning("Skipping invalid target entry: %s", item)
            continue

        slow_ms = int(item.get("slow_ms", 800))

        targets.append(
            Target(
                name=item["name"],
                url=item["url"],
                slow_ms=slow_ms
            )
        )

    return targets
