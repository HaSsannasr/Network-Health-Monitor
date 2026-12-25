"""Data models for targets and check results."""
from dataclasses import dataclass


@dataclass
class Target:
    name: str
    url: str
    slow_ms: int = 800


@dataclass
class Result:
    target: Target
    status: str  # "UP", "SLOW", or "DOWN"
    code: int | None = None
    elapsed_ms: float | None = None