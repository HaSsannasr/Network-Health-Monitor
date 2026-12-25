"""Role 1 - checks.py  (no internet needed: requests.get is replaced by a fake)"""
import time
import unittest
from unittest.mock import MagicMock, patch

import requests

import helpers  # noqa: F401
from checks import check_target
from models import Target


def fake_response(code, delay=0.0):
    def _get(url, timeout):
        time.sleep(delay)
        return MagicMock(status_code=code)
    return _get


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.target = Target("Site", "https://site.example", slow_ms=500)

    def test_up(self):
        with patch("checks.requests.get", side_effect=fake_response(200)):
            r = check_target(self.target)
        self.assertEqual((r.status, r.code), ("UP", 200))
        self.assertIsInstance(r.elapsed_ms, int)

    def test_slow(self):
        target = Target("Slow", "https://slow.example", slow_ms=10)
        with patch("checks.requests.get", side_effect=fake_response(200, delay=0.05)):
            r = check_target(target)
        self.assertEqual(r.status, "SLOW")
        self.assertGreater(r.elapsed_ms, 10)

    def test_http_400_and_above_is_down(self):
        for code in (400, 403, 404, 500, 503):
            with self.subTest(code=code), \
                    patch("checks.requests.get", side_effect=fake_response(code)):
                r = check_target(self.target)
                self.assertEqual((r.status, r.code), ("DOWN", code))

    def test_redirect_codes_are_not_down(self):
        with patch("checks.requests.get", side_effect=fake_response(301)):
            self.assertEqual(check_target(self.target).status, "UP")

    def test_failed_requests_are_down_not_crash(self):
        errors = [requests.Timeout("timed out"), requests.ConnectionError("refused"),
                  requests.exceptions.SSLError("bad cert"),
                  requests.exceptions.InvalidURL("bad url")]
        for exc in errors:
            with self.subTest(error=type(exc).__name__), \
                    patch("checks.requests.get", side_effect=exc):
                r = check_target(self.target)
                self.assertEqual(r.status, "DOWN")
                self.assertIsNone(r.code)
                self.assertIsInstance(r.elapsed_ms, int)  # filled in even when DOWN

    def test_timeout_is_passed_to_requests(self):
        with patch("checks.requests.get", side_effect=fake_response(200)) as get:
            check_target(self.target, timeout=2)
        get.assert_called_once_with(self.target.url, timeout=2)

    def test_every_check_is_logged(self):
        cases = [(fake_response(200), "INFO"), (requests.Timeout("x"), "ERROR")]
        for effect, level in cases:
            with self.subTest(level=level), \
                    patch("checks.requests.get", side_effect=effect), \
                    self.assertLogs("checks", "INFO") as logs:
                check_target(self.target)
            self.assertTrue(logs.output[0].startswith(level))


if __name__ == "__main__":
    unittest.main()
