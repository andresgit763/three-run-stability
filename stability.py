"""Measure agreement between three binary reviews of the same files."""

from dataclasses import dataclass
from itertools import combinations
from statistics import fmean, stdev
from typing import Mapping


@dataclass(frozen=True)
class Agreement:
    flag_counts: tuple[int, int, int]
    count_cv: float | None
    unanimous: float
    pairwise: float
    ac1: float


def compare(first: Mapping[str, bool], second: Mapping[str, bool],
            third: Mapping[str, bool]) -> Agreement:
    """Each run must explicitly record True or False for every file."""
    runs = first, second, third
    if not first or any(run.keys() != first.keys() for run in runs):
        raise ValueError("All runs must cover the same nonempty set of files")
    if any(type(label) is not bool for run in runs for label in run.values()):
        raise ValueError("Use True or False for each file, with no missing labels")

    counts = tuple(sum(run.values()) for run in runs)
    mean_count = fmean(counts)
    count_cv = stdev(counts) / mean_count if mean_count else None

    # Align by file ID. Row order is allowed to change between runs.
    unanimous = matching_pairs = 0
    for file in first:
        labels = first[file], second[file], third[file]
        unanimous += len(set(labels)) == 1
        matching_pairs += sum(a == b for a, b in combinations(labels, 2))

    n = len(first)
    pairwise = matching_pairs / (3 * n)

    # Gwet's AC1 for two categories, with complete observations.
    p = sum(counts) / (3 * n)
    chance = 2 * p * (1 - p)
    ac1 = (pairwise - chance) / (1 - chance)
    return Agreement(counts, count_cv, unanimous / n, pairwise, ac1)


def example():
    return (
        {"A": True, "B": True,  "C": False, "D": False},
        {"A": True, "B": False, "C": True,  "D": False},
        {"A": True, "B": False, "C": False, "D": True},
    )


if __name__ == "__main__":
    runs = example()
    for name, inputs in [("As shown", runs), ("Repeat run 1", (runs[0],) * 3)]:
        result = compare(*inputs)
        print(name)
        print("  Files flagged per run", result.flag_counts)
        print(f"  All three agree       {result.unanimous:.0%}")
        print(f"  Pairs agree           {result.pairwise:.0%}")
        print(f"  Gwet's AC1            {result.ac1:.2f}")
