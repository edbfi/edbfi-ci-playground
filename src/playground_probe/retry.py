# SPDX-License-Identifier: AGPL-3.0-only
"""Delay calculation for retried probes."""


def backoff_delay(attempt: int, base: float = 0.5, cap: float = 30.0) -> float:
    """Return the delay before retry `attempt` (0-based), never above `cap` seconds."""
    if attempt < 0:
        raise ValueError("attempt must not be negative")
    try:
        return min(cap, base * 2.0**attempt)
    except OverflowError:
        return cap
