"""Shared test helpers.

The project uses flat imports (from models import Target), so the starter/
folder must be on sys.path. Every test file imports this module first.
"""
import logging
import os
import sys
import tempfile
from pathlib import Path

STARTER = Path(__file__).resolve().parent.parent
if str(STARTER) not in sys.path:
    sys.path.insert(0, str(STARTER))


class InTempDir:
    """Run a test inside an empty temporary folder (report.pdf, monitor.log,
    history.json are written to the current folder)."""

    def __enter__(self):
        self._old = os.getcwd()
        self._tmp = tempfile.TemporaryDirectory()
        os.chdir(self._tmp.name)
        return Path(self._tmp.name)

    def __exit__(self, *exc):
        reset_logging()
        os.chdir(self._old)
        self._tmp.cleanup()


def reset_logging():
    """Close and remove every root handler so monitor.log is released."""
    root = logging.getLogger()
    for handler in list(root.handlers):
        root.removeHandler(handler)
        handler.close()
