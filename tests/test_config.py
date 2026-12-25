"""Role 2 - config.py"""
import json
import unittest

import helpers
from config import load_targets


def write(folder, name, content):
    path = folder / name
    path.write_text(content if isinstance(content, str) else json.dumps(content),
                    encoding="utf-8")
    return str(path)  # absolute path: config.py joins it to its own folder unchanged


class ConfigTests(unittest.TestCase):
    def test_shipped_targets_json_loads(self):
        targets = load_targets()
        self.assertGreater(len(targets), 0)
        for t in targets:
            self.assertTrue(t.url.startswith("http"))

    def test_reads_targets_and_default_slow_ms(self):
        with helpers.InTempDir() as d:
            path = write(d, "t.json", [
                {"name": "A", "url": "https://a.com", "slow_ms": 300},
                {"name": "B", "url": "https://b.com"},
            ])
            targets = load_targets(path)
        self.assertEqual([t.name for t in targets], ["A", "B"])
        self.assertEqual([t.slow_ms for t in targets], [300, 800])

    def test_skips_entries_without_name_or_url(self):
        with helpers.InTempDir() as d:
            path = write(d, "t.json", [{"name": "no url"}, {"url": "https://x.com"},
                                       {"name": "ok", "url": "https://ok.com"}])
            with self.assertLogs("config", "WARNING"):
                targets = load_targets(path)
        self.assertEqual([t.name for t in targets], ["ok"])

    def test_missing_file_gives_empty_list(self):
        with helpers.InTempDir() as d:
            with self.assertLogs("config", "ERROR"):
                self.assertEqual(load_targets(str(d / "nope.json")), [])

    def test_broken_json_gives_empty_list(self):
        with helpers.InTempDir() as d:
            path = write(d, "bad.json", "[{not json")
            with self.assertLogs("config", "ERROR"):
                self.assertEqual(load_targets(path), [])


if __name__ == "__main__":
    unittest.main()
