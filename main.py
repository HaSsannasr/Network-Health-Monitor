
# ==========================================
# BLOCK 1: IMPORT LIBRARIES AND PROJECT FILES
# ==========================================

import logging


# Member 2 - config.py
# Loads targets from targets.json
from config import load_targets


# Member 2 - models.py
# Defines Target and Result classes
from models import Target, Result


# Member 1 - checks.py
# Checks one target and returns its result
from checks import check_target


# Member 3 - report.py
# Displays the final monitoring report
from report import print_summary


# Member 3 - logging_config.py
# Configures logging
from logging_config import setup_logging


# ==========================================
# BLOCK 2: CREATE LOGGER
# ==========================================

logger = logging.getLogger(__name__)


# ==========================================
# BLOCK 3: MAIN FUNCTION
# ==========================================

def main():

    # Member 3 - logging_config.py
    setup_logging()

    logger.info("Network Health Monitor started.")

    # Member 2 - config.py
    # Returns Target objects defined in models.py
    targets: list[Target] = load_targets()

    logger.info("Number of targets loaded: %s", len(targets))

    # Create a list to store Result objects
    # Member 2 - models.py
    results: list[Result] = []

    # Go through every Target object
    for target in targets:

        # Member 1 - checks.py
        # Check the target and receive a Result object
        result: Result = check_target(target)

        # Add the result to the results list
        results.append(result)

    # Member 3 - report.py
    # Display all monitoring results
    print_summary(results)

    logger.info("Network Health Monitor finished.")


# ==========================================
# BLOCK 4: RUN THE PROGRAM
# ==========================================

# Fixed Python Special Names: __name__, __main__
if __name__ == "__main__":

    main()


# ==========================================
# END OF MAIN.PY
# ==========================================
