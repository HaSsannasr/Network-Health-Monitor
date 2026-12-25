"""Stretch - cli.py and run_monitor.py"""
import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import helpers
import run_monitor
from cli import parse_args
from models import Result


class CliTests(unittest.TestCase):
    def test_defaults(self):
        args = parse_args([])
        self.assertEqual((args.config, args.rounds, args.interval),
                         ("targets.json", 1, 10))

    def test_bad_values_are_rejected(self):
        for argv in (["--rounds", "0"], ["--interval", "-1"], ["--rounds", "x"]):
            with self.subTest(argv=argv), redirect_stderr(io.StringIO()), \
                    self.assertRaises(SystemExit):
                parse_args(argv)


class RunMonitorTests(unittest.TestCase):
    def test_two_rounds_write_history(self):
        def fake_check(target):
            return Result(target, "UP", 200, 50)

        with helpers.InTempDir() as d:
            config = d / "t.json"
            config.write_text(json.dumps([{"name": "A", "url": "https://a.com"}]))
            out = io.StringIO()
            with patch("run_monitor.check_target", side_effect=fake_check), \
                    redirect_stdout(out):
                code = run_monitor.main(["--config", str(config), "--rounds", "2",
                                         "--interval", "0", "--history", "h.json"])
            history = json.loads((d / "h.json").read_text())
        self.assertEqual(code, 0)
        self.assertEqual(len(history), 2)
        self.assertIn("100.0%", out.getvalue())

    def test_missing_config_exits_cleanly(self):
        with helpers.InTempDir() as d:
            code = run_monitor.main(["--config", str(d / "nope.json"), "--no-history"])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
