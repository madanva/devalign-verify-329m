"""Small statistics helpers for paper tables."""

from __future__ import annotations

import math


def wilson_interval(
    successes: int,
    total: int,
    z: float = 1.959963984540054,
) -> list[float] | None:
    """Wilson score interval for a binomial proportion; None if total==0."""
    if total <= 0:
        return None
    if successes < 0 or successes > total:
        raise ValueError("successes must be in [0, total]")
    phat = successes / total
    z2 = z * z
    denom = 1.0 + z2 / total
    center = (phat + z2 / (2.0 * total)) / denom
    margin = (z * math.sqrt((phat * (1.0 - phat) + z2 / (4.0 * total)) / total)) / denom
    return [max(0.0, center - margin), min(1.0, center + margin)]


def rate_with_wilson(successes: int, total: int) -> dict[str, float | int | list[float] | None]:
    return {
        "successes": successes,
        "total": total,
        "rate": (successes / total) if total else None,
        "wilson_95": wilson_interval(successes, total),
    }
