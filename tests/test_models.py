"""Role 2 - models.py"""
import unittest

import helpers  # noqa: F401  (puts starter/ on sys.path)
from models import Result, Target


class ModelsTests(unittest.TestCase):
    def test_target_default_slow_ms(self):
        self.assertEqual(Target("A", "https://a.com").slow_ms, 800)

    def test_result_defaults_for_down(self):
        r = Result(Target("A", "https://a.com"), "DOWN")
        self.assertIsNone(r.code)
        self.assertIsNone(r.elapsed_ms)

    def test_result_keeps_its_target(self):
        t = Target("A", "https://a.com", 300)
        self.assertIs(Result(t, "UP", 200, 120).target, t)


if __name__ == "__main__":
    unittest.main()
