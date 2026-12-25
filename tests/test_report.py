"""Role 3 - report.py"""
import io
import unittest
from contextlib import redirect_stdout

import helpers
from models import Result, Target
from report import prepare_rows, print_summary


def sample_results():
    return [
        Result(Target("Up site", "https://a.com"), "UP", 200, 120),
        Result(Target("Slow site", "https://b.com"), "SLOW", 200, 1500),
        Result(Target("Down site", "https://c.com"), "DOWN", None, 5003),
    ]


class ReportTests(unittest.TestCase):
    def test_rows_show_na_when_there_is_no_code(self):
        headers, rows = prepare_rows(sample_results())
        self.assertEqual(headers, ["Name", "Status", "Code", "Time (ms)"])
        self.assertEqual(rows[2], ["Down site", "DOWN", "N/A", 5003])

    def test_print_summary_prints_table_and_writes_pdf(self):
        with helpers.InTempDir() as d:
            out = io.StringIO()
            with redirect_stdout(out):
                print_summary(sample_results())
            pdf = d / "report.pdf"
            self.assertTrue(pdf.exists())
            self.assertTrue(pdf.read_bytes().startswith(b"%PDF"))
        text = out.getvalue()
        for word in ("Up site", "SLOW", "DOWN", "N/A"):
            self.assertIn(word, text)

    def test_empty_results_do_not_crash(self):
        with helpers.InTempDir():
            with redirect_stdout(io.StringIO()):
                print_summary([])


if __name__ == "__main__":
    unittest.main()
