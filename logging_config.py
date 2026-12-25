
# ==========================================
# BLOCK 1: IMPORT LIBRARY
# ==========================================


import logging


# ==========================================
# BLOCK 2: DEFINE PROJECT LOG FILTER
# ==========================================

class ProjectLogFilter(logging.Filter):

    def filter(self, record):

        
        return record.name in (
            "checks",
            "config",
            "main",

            "__main__",

            "report"
        )


# ==========================================
# BLOCK 3: CONFIGURE LOGGING
# ==========================================

def setup_logging():

    # --------------------------------------
    # BLOCK 3.1: GET ROOT LOGGER
    # --------------------------------------

    root_logging_system = logging.getLogger()

    root_logging_system.setLevel(logging.INFO)

    root_logging_system.handlers.clear()


    # --------------------------------------
    # BLOCK 3.2: CREATE LOG FORMATTER
    # --------------------------------------

    log_message_format = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )


    # --------------------------------------
    # BLOCK 3.3: CREATE LOG HANDLERS
    # --------------------------------------

    terminal_log_destination = logging.StreamHandler()

   
    log_file_destination = logging.FileHandler(
        "monitor.log",
        encoding="utf-8"
    )


    # --------------------------------------
    # BLOCK 3.4: ADD PROJECT FILTER
    # --------------------------------------

   
    project_log_filter = ProjectLogFilter()

    terminal_log_destination.addFilter(project_log_filter)

    log_file_destination.addFilter(project_log_filter)


    # --------------------------------------
    # BLOCK 3.5: SET HANDLER FORMATTERS
    # --------------------------------------

    terminal_log_destination.setFormatter(log_message_format)

    log_file_destination.setFormatter(log_message_format)


    # --------------------------------------
    # BLOCK 3.6: CONNECT HANDLERS
    # --------------------------------------

    root_logging_system.addHandler(terminal_log_destination)

    root_logging_system.addHandler(log_file_destination)


# ==========================================
# BLOCK 4: PROJECT LOGGING FILES
# ==========================================





# ==========================================
# BLOCK 5: HOW TO USE LOGGING IN MAIN.PY
# ==========================================

# ------------------------------------------
# EXAMPLE 1: IMPORT AND CONFIGURE LOGGING
# ------------------------------------------


# from logging_config import setup_logging

# setup_logging()



# ==========================================
# END OF LOGGING_CONFIG.PY
# ==========================================
