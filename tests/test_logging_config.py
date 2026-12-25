"""Role 3 - logging_config.py"""
import logging
import unittest

import helpers
from logging_config import setup_logging


class LoggingTests(unittest.TestCase):
    def test_project_messages_go_to_monitor_log(self):
        with helpers.InTempDir() as d:
            setup_logging()
            logging.getLogger("checks").warning("Site is SLOW")
            logging.getLogger("urllib3").warning("library noise")
            helpers.reset_logging()
            text = (d / "monitor.log").read_text(encoding="utf-8")
        self.assertIn("WARNING - checks - Site is SLOW", text)
        self.assertNotIn("library noise", text)  # filtered out by ProjectLogFilter

    def test_console_and_file_handlers(self):
        with helpers.InTempDir():
            setup_logging()
            kinds = {type(h) for h in logging.getLogger().handlers}
            self.assertIn(logging.FileHandler, kinds)
            self.assertIn(logging.StreamHandler, kinds)

    def test_calling_twice_does_not_duplicate_handlers(self):
        with helpers.InTempDir():
            setup_logging()
            setup_logging()
            self.assertEqual(len(logging.getLogger().handlers), 2)


if __name__ == "__main__":
    unittest.main()
