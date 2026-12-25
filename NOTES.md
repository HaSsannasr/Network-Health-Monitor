# NOTES — decisions we made

We will be asked about these on day 6. Every member should be able to explain
all of them.

## 1. Interfaces agreed between modules (decided first)

| Name | Module | Signature |
|---|---|---|
| `Target` | models.py | `Target(name: str, url: str, slow_ms: int = 800)` (dataclass) |
| `Result` | models.py | `Result(target, status, code=None, elapsed_ms=None)` (dataclass) |
| `load_targets` | config.py | `load_targets(config_path="targets.json") -> list[Target]` |
| `check_target` | checks.py | `check_target(target, timeout=5) -> Result` |
| `setup_logging` | logging_config.py | `setup_logging()` |
| `print_summary` | report.py | `print_summary(results_list)` |

The checker's rules were written down in `Checker_Code/README.txt` before the
other modules were finished, so everyone coded against the same contract.

## 2. Decisions and why

1. **Status is a plain string** (`"UP"`, `"SLOW"`, `"DOWN"`), not an Enum.
   It's simple to compare, print and save to JSON.
2. **HTTP code ≥ 400 means DOWN.** A 404 or 500 means the service isn't doing
   its job, even though it answered.
3. **SLOW is measured in milliseconds** per target (`slow_ms`, default 800),
   so a slow API and a fast homepage can each have a fair limit.
4. **Timeout of 5 seconds** on every request (`requests.get(..., timeout=5)`).
   Without a timeout, one dead site could make the monitor hang forever.
5. **Time is measured with `time.perf_counter()`** around the whole request and
   rounded to whole ms. It's still filled in when the site is DOWN, so we can
   see how long the request waited before failing.
6. **A failed request never crashes the monitor.** `checks.py` catches
   `requests.RequestException`, the parent class of Timeout, ConnectionError,
   SSLError and the rest, and returns DOWN with `code=None`.
7. **`code=None` when there is no answer**, and `report.py` shows `N/A` for it.
8. **The config path is relative to `config.py`** (`Path(__file__).resolve().parent`).
   Our first runs logged `Config file not found: targets.json` because we
   started Python from a different folder. Building the path from `__file__`
   fixed that.
9. **A bad config doesn't stop the program.** A missing file or broken JSON is
   logged as ERROR and returns `[]`, and an entry without `name`/`url` is skipped
   with a WARNING.
10. **Log levels match the status**: UP → INFO, SLOW → WARNING, DOWN → ERROR,
    so the level itself shows the problem.
11. **Logging goes to the console and to `monitor.log`** with one format:
    `time - level - module - message`.
12. **`ProjectLogFilter`** only lets our own modules' messages through
    (`checks`, `config`, `main`, `__main__`, `report`). Without it, `requests`
    and `urllib3` filled the log with their own messages.
13. **`setup_logging()` clears old handlers first**, so calling it twice doesn't
    print every line twice.
14. **The report uses `tabulate` for the terminal and `fpdf2` for a PDF** with
    a colour for each status (green UP, yellow SLOW, red DOWN).
15. **`main.py` only wires modules together.** The stretch features are in a
    separate entry point, `run_monitor.py`, so the required version stays short
    and easy to explain.
16. **History is a JSON list of rounds** (time + results). A missing or broken
    `history.json` starts a new history instead of crashing.
17. **SLOW counts as available** in availability %, because the site did
    answer. SLOW is still shown separately so it isn't hidden.
18. **Tests use `unittest` and a fake `requests.get`**, so they run the same
    with or without internet, at home, in the lab or in Colab.

## 3. Things we noticed

- **Wikipedia returns 403** (so it shows DOWN) with our checker. Wikipedia
  refuses requests that use the default `python-requests` User-Agent. This
  shows that rule 2 works: the site answered, but with an error code.
- **Wikipedia has `slow_ms: 30`** in `targets.json` on purpose, to show SLOW
  when it does answer. Almost no site answers in under 30 ms.
- **The same site can be SLOW on one run and UP on the next** (Python.org took
  2695 ms once, then 227 ms). The first request is slower because of DNS and
  the TLS handshake. This is why repeating rounds and availability % are useful.

## 4. Known limits / ideas (not done)

- `config.py` crashes on a `slow_ms` that isn't a number (`"slow_ms": "fast"`
  → `ValueError`) and on a list item that isn't an object (`[1, 2]` →
  `TypeError`). Possible fix: wrap the `int()` in `try/except ValueError`, and
  check `isinstance(item, dict)` before reading the keys.
- `config.py` expects a list at the top level. An object like
  `{"targets": [...]}` loads 0 targets.
- `report.pdf` is overwritten every round. The terminal table and
  `history.json` keep the earlier rounds.
- Add a retry before marking DOWN, to avoid false alarms.
- Send a custom `User-Agent` header so sites like Wikipedia answer with 200.
- Check targets in parallel when there are many.
