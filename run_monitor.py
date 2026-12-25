
# ==========================================
# RUN_MONITOR.PY  (stretch features)
# Same wiring as main.py, plus:
#   - argparse options (cli.py)
#   - several rounds, N seconds apart
#   - history.json + availability % (history.py)
#
# main.py stays the simple required entry point.
#
#   python run_monitor.py
#   python run_monitor.py --rounds 3 --interval 5
#   python run_monitor.py --config my_targets.json
# ==========================================

# ==========================================
# BLOCK 1: IMPORT LIBRARIES AND PROJECT FILES
# ==========================================

import logging
import time

from cli import parse_args
from config import load_targets
from models import Target, Result
from checks import check_target
from report import print_summary
from logging_config import setup_logging
from history import load_history, add_round, save_history
from history import calculate_availability, print_availability


# ==========================================
# BLOCK 2: CREATE LOGGER
# ==========================================

# Run as a script this is "__main__", which logging_config's filter allows.
logger = logging.getLogger(__name__)


# ==========================================
# BLOCK 3: ONE ROUND OF CHECKS
# ==========================================

def run_round(targets: list[Target]) -> list[Result]:
    """Check every target once and return the results."""

    results: list[Result] = []

    for target in targets:
        results.append(check_target(target))

    return results


# ==========================================
# BLOCK 4: MAIN FUNCTION
# ==========================================

def main(argv=None):

    args = parse_args(argv)

    setup_logging()

    logger.info("Network Health Monitor started (rounds=%s, interval=%ss).",
                args.rounds, args.interval)

    targets: list[Target] = load_targets(args.config)

    logger.info("Number of targets loaded: %s", len(targets))

    if not targets:
        logger.error("No targets to check. Look at the config file: %s", args.config)
        return 1

    history = [] if args.no_history else load_history(args.history)

    try:
        for round_number in range(1, args.rounds + 1):

            logger.info("Round %s of %s started.", round_number, args.rounds)

            results = run_round(targets)

            print(f"\nRound {round_number} of {args.rounds}")
            print_summary(results)

            if not args.no_history:
                add_round(history, results)
                save_history(history, args.history)

            if round_number < args.rounds:
                logger.info("Next round in %s seconds (Ctrl+C to stop).", args.interval)
                time.sleep(args.interval)

    except KeyboardInterrupt:
        logger.warning("Stopped by the user.")

    if not args.no_history:
        print("\nAvailability (UP or SLOW counts as available)")
        print_availability(calculate_availability(history))

    logger.info("Network Health Monitor finished.")

    return 0


# ==========================================
# BLOCK 5: RUN THE PROGRAM
# ==========================================

if __name__ == "__main__":

    raise SystemExit(main())


# ==========================================
# END OF RUN_MONITOR.PY
# ==========================================
