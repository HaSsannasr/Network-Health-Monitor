
# ==========================================
# CLI.PY  (stretch feature)
# Command-line options with argparse.
# ==========================================

# ==========================================
# BLOCK 1: IMPORT LIBRARY
# ==========================================

import argparse


# ==========================================
# BLOCK 2: CHECK NUMBER OPTIONS
# ==========================================

def positive_int(text):
    """--rounds must be 1 or more."""

    value = int(text)

    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")

    return value


def non_negative_float(text):
    """--interval must be 0 or more."""

    value = float(text)

    if value < 0:
        raise argparse.ArgumentTypeError("must be 0 or more")

    return value


# ==========================================
# BLOCK 3: READ THE OPTIONS
# ==========================================

def parse_args(argv=None):
    """Read the command-line options. argv=None means use the real command line."""

    parser = argparse.ArgumentParser(
        description="Network Health Monitor: check HTTP services and print a summary."
    )

    parser.add_argument(
        "--config", default="targets.json",
        help="JSON file with the targets (default: targets.json)"
    )

    parser.add_argument(
        "--rounds", type=positive_int, default=1,
        help="how many rounds of checks to run (default: 1)"
    )

    parser.add_argument(
        "--interval", type=non_negative_float, default=10,
        help="seconds to wait between rounds (default: 10)"
    )

    parser.add_argument(
        "--history", default="history.json",
        help="JSON file that keeps past results (default: history.json)"
    )

    parser.add_argument(
        "--no-history", action="store_true",
        help="do not read or write the history file"
    )

    return parser.parse_args(argv)


# ==========================================
# END OF CLI.PY
# ==========================================
