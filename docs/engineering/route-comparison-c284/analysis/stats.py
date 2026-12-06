"""The decision rule's methods for uncertainty (C284, TASK-023 and TASK-024; REQ-022, REQ-023).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/analysis/stats.py   # the precision table

DECISION-RULE.md section 9 names these methods; ``analysis/analyze.py`` applies them to the attempts:

* ``wilson``: the Wilson score interval of one success rate;
* ``newcombe``: Newcombe's hybrid score interval (method 10) of the difference of two success rates;
* ``paired_summary``: the paired ratio of each scored variant (the geometric mean of its included pairs' ratios) and
  their median;
* ``cluster_bootstrap``: a percentile interval of a statistic, resampling the scored variants with replacement and
  keeping every attempt of a drawn variant, with a fixed seed so that the same records give the same interval.

``precision`` gives what the pilot's numbers can resolve: the interval of the success difference for the possible
counts of failures, and the number of attempts per route that a 5-point margin would need. Standard library only.
"""
from __future__ import annotations

import json
import math
import random
import statistics

Z95 = 1.959963984540054
RESAMPLES = 10000
SEED = 20261206


def wilson(successes: int, n: int, z: float = Z95) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return (max(0.0, centre - half), min(1.0, centre + half))


def newcombe(s1: int, n1: int, s2: int, n2: int, z: float = Z95) -> tuple[float, float, float]:
    """The difference p1 - p2 with Newcombe's hybrid score interval (method 10)."""
    p1, p2 = s1 / n1, s2 / n2
    l1, u1 = wilson(s1, n1, z)
    l2, u2 = wilson(s2, n2, z)
    d = p1 - p2
    lower = d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    upper = d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return (d, lower, upper)


def geometric_mean(xs: list[float]) -> float:
    return math.exp(sum(math.log(x) for x in xs) / len(xs))


def paired_summary(pairs: dict[str, list[float]]) -> tuple[float | None, dict[str, float]]:
    """``pairs``: for each scored variant, the ratios of its included pairs. The variant's ratio is their geometric
    mean; the summary is the median over the variants with at least one included pair."""
    per = {task: geometric_mean(r) for task, r in pairs.items() if r}
    return (statistics.median(per.values()) if per else None, per)


def cluster_bootstrap(clusters: list, statistic, resamples: int = RESAMPLES, seed: int = SEED,
                      level: float = 0.95) -> tuple[float | None, float | None]:
    """Percentile interval of ``statistic(sample)``, where each sample draws len(clusters) clusters with replacement.
    Samples whose statistic is None (no included pair) are left out, and their number is not hidden: the caller
    reports it with ``bootstrap_undefined``."""
    rng = random.Random(seed)
    values = []
    for _ in range(resamples):
        sample = [clusters[rng.randrange(len(clusters))] for _ in clusters]
        v = statistic(sample)
        if v is not None:
            values.append(v)
    if not values:
        return (None, None)
    values.sort()
    lo = values[int(math.floor((1 - level) / 2 * len(values)))]
    hi = values[min(len(values) - 1, int(math.ceil((1 + level) / 2 * len(values))) - 1)]
    return (lo, hi)


def attempts_for_margin(margin: float, z: float = Z95) -> int:
    """The least n per route at which n successes of n on both routes give a Newcombe lower bound above -margin."""
    n = 1
    while newcombe(n, n, n, n, z)[1] <= -margin:
        n += 1
    return n


def precision(n: int = 30, margin: float = 0.05) -> dict:
    rows = []
    for failures_cheaper in range(0, 4):
        for failures_other in range(0, 2):
            d, lo, hi = newcombe(n - failures_cheaper, n, n - failures_other, n)
            rows.append({"failures_cheaper_route": failures_cheaper, "failures_other_route": failures_other,
                         "difference_points": round(100 * d, 1), "interval_points": [round(100 * lo, 1), round(100 * hi, 1)],
                         "non_inferiority_shown": lo > -margin})
    return {"attempts_per_route": n, "margin_points": round(100 * margin, 1), "rows": rows,
            "attempts_per_route_for_margin_without_failures": attempts_for_margin(margin),
            "one_attempt_points": round(100 / n, 2)}


if __name__ == "__main__":
    print(json.dumps(precision(), indent=1))
