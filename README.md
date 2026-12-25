# Network Health Monitor — team README

![Unit Tests](https://github.com/HaSsannasr/Network-Health-Monitor/actions/workflows/tests.yml/badge.svg)

Checks a list of HTTP services, logs every check to the console and to
`monitor.log`, classifies each one as **UP**, **SLOW** or **DOWN**, prints a
summary table and saves it as `report.pdf`.

## Setup (once)

Python 3.10 or newer (the code uses `int | None` type hints).

```bash
pip install -r requirements.txt
```

`requirements.txt` installs `requests` (HTTP checks), `tabulate` (terminal
table) and `fpdf2` (PDF report). `report.py` does `from fpdf import FPDF`,
and that import comes from the **fpdf2** package, not the old `fpdf`.

## Run

Run these from the repository root folder:

| Command | What it does |
|---|---|
| `python main.py` | Required version: one round with `targets.json` |
| `python run_monitor.py` | Stretch version: same checks plus the options below |
| `python run_monitor.py --rounds 3 --interval 5` | 3 rounds, 5 seconds apart, then availability % |
| `python run_monitor.py --config my_targets.json` | Use another config file |
| `python run_monitor.py --no-history` | Don't read or write `history.json` |
| `python run_monitor.py --help` | List every option |

Output files (written to the folder you run from):

- `monitor.log`: every check, with a time stamp
- `report.pdf`: the summary table as a PDF
- `history.json`: every round (`run_monitor.py` only)

## Rules (agreed by the team)

| Status | When |
|---|---|
| **UP** | answered with HTTP code < 400 in `slow_ms` milliseconds or less |
| **SLOW** | answered with code < 400 but took more than `slow_ms` |
| **DOWN** | HTTP code ≥ 400, or no answer at all (timeout, DNS, refused, SSL …) |

- Every request has a **5 second timeout** (`check_target(target, timeout=5)`).
- `code` is `None` when the site did not answer. The report shows `N/A`.
- `elapsed_ms` is a whole number, and it is filled in even when DOWN.
- Availability % = (UP + SLOW) ÷ all checks × 100.

## Config file (`targets.json`)

```json
[
  { "name": "Python.org", "url": "https://www.python.org", "slow_ms": 800 },
  { "name": "Example",    "url": "https://example.com" }
]
```

- `name` and `url` are required. An entry missing either is skipped with a warning.
- `slow_ms` is optional (default **800**).
- A relative path is looked up **next to `config.py`**, not in the current folder.

## Files and owners

| File | Owner (role) | What it does |
|---|---|---|
| `main.py` | all | Only connects the modules (required entry point) |
| `models.py` | 2. Config & models | `Target(name, url, slow_ms)` and `Result(target, status, code, elapsed_ms)` |
| `config.py` | 2. Config & models | `load_targets(path)` turns the JSON into a list of `Target` |
| `targets.json` | 2. Config & models | The services to check |
| `checks.py` | 1. Checker | `check_target(target, timeout=5)` runs one GET and returns a `Result`; never crashes |
| `logging_config.py` | 3. Reporting & logging | `setup_logging()` sends logs to the console and `monitor.log`, project loggers only |
| `report.py` | 3. Reporting & logging | `print_summary(results)` prints the terminal table and writes `report.pdf` |
| `history.py` | stretch (3) | `load_history`, `add_round`, `save_history`, `calculate_availability`, `print_availability` |
| `cli.py` | stretch (4) | `parse_args()` reads `--config`, `--rounds`, `--interval`, `--history`, `--no-history` |
| `run_monitor.py` | stretch (4) | Wires everything plus rounds and history |
| `tests/` | 4. Resilience & docs | One test file per module |
| `NOTES.md` | 4. Resilience & docs | Our decisions, for day 6 |
| `docs/` | 4. Resilience & docs | Technical report, overview sheet, diagram, presentation deck, and sample outputs |

## Tests

```bash
python -m unittest discover -s tests -v
```

There are 28 tests and they need **no internet**. `requests.get` is replaced
by a fake (`unittest.mock.patch`), so UP, SLOW, DOWN, timeouts and refused
connections can all be tested reliably. Files the tests write (`report.pdf`,
`monitor.log`, `history.json`) go into a temporary folder.

| Test file | Checks |
|---|---|
| `test_models.py` | defaults of `Target` / `Result` |
| `test_config.py` | good file, skipped entries, missing file, broken JSON |
| `test_checks.py` | UP, SLOW, 4xx/5xx DOWN, timeout/connection/SSL DOWN, timeout value, logging |
| `test_report.py` | `N/A` for missing code, table printed, valid PDF written, empty list |
| `test_logging_config.py` | file + console handlers, project filter, no duplicate handlers |
| `test_history.py` | save/load, availability maths, broken history file |
| `test_cli_and_run.py` | argparse defaults and bad values, 2 rounds end to end, missing config |

