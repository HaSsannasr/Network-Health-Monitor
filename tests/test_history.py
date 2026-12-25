"""Stretch - history.py"""
import unittest

import helpers
from history import (add_round, calculate_availability, load_history,
                     save_history)
from models import Result, Target


def one_round(a_status, b_status):
    a, b = Target("A", "https://a.com"), Target("B", "https://b.com")
    return [Result(a, a_status, 200, 100), Result(b, b_status, None, 5000)]


class HistoryTests(unittest.TestCase):
    def test_save_and_load_round_trip(self):
        with helpers.InTempDir() as d:
            path = d / "history.json"
            history = add_round(load_history(path), one_round("UP", "DOWN"))
            save_history(history, path)
            loaded = load_history(path)
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["results"][1]["code"], None)

    def test_availability_counts_slow_as_available(self):
        history = []
        add_round(history, one_round("UP", "DOWN"))
        add_round(history, one_round("SLOW", "DOWN"))
        add_round(history, one_round("DOWN", "UP"))
        stats = calculate_availability(history)
        self.assertEqual(stats["A"]["availability"], 66.7)
        self.assertEqual(stats["B"]["availability"], 33.3)
        self.assertEqual(stats["A"]["checks"], 3)

    def test_missing_or_broken_file_gives_empty_history(self):
        with helpers.InTempDir() as d:
            self.assertEqual(load_history(d / "none.json"), [])
            (d / "bad.json").write_text("garbage")
            self.assertEqual(load_history(d / "bad.json"), [])


if __name__ == "__main__":
    unittest.main()
