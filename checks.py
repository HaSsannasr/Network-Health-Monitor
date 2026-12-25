"""Checker: check one target with an HTTP GET and return a Result."""
import logging
import time

import requests

from models import Result, Target

logger = logging.getLogger(__name__)


def check_target(target, timeout=5):
    """Check one target. A failed request gives DOWN instead of crashing."""
    code = None
    error = None
    start = time.perf_counter()

    try:
        response = requests.get(target.url, timeout=timeout)
        code = response.status_code
    except requests.RequestException as exc:
        error = exc

    elapsed_ms = round((time.perf_counter() - start) * 1000)

    if error is not None or code >= 400:
        status = "DOWN"
    elif elapsed_ms > target.slow_ms:
        status = "SLOW"
    else:
        status = "UP"

    if status == "UP":
        logger.info("%s is UP (code=%s, %s ms)", target.name, code, elapsed_ms)
    elif status == "SLOW":
        logger.warning("%s is SLOW (code=%s, %s ms)", target.name, code, elapsed_ms)
    elif error is None:
        logger.error("%s is DOWN (code=%s, %s ms)", target.name, code, elapsed_ms)
    else:
        logger.error("%s is DOWN (no response, %s ms): %s", target.name, elapsed_ms, error)

    return Result(target=target, status=status, code=code, elapsed_ms=elapsed_ms)
