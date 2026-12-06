"""Deterministic delay: observed − scheduled (seconds). LLM never computes this."""
from __future__ import annotations

from datetime import datetime


def compute_delay_seconds(observed: datetime | None, scheduled: datetime | None) -> int | None:
    if observed is None or scheduled is None:
        return None
    # note: if one value is naive and the other aware, subtraction raises and we fall back to None
    try:
        return int((observed - scheduled).total_seconds())
    except Exception:
        return None
