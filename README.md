# Repeatability of LLM code reviews

In my BSP4 replication study, I ran an LLM code review tool three times on each of three Java projects with the same settings. On one project, **53% of files** switched between flagged and unflagged at least once.

## Four-file example

In this toy example, the tool flags two files on every run. A stays flagged while the second flag moves from B to C to D.

| File | Run 1 | Run 2 | Run 3 |
| :--- | :---: | :---: | :---: |
| A | Flagged | Flagged | Flagged |
| B | Flagged | — | — |
| C | — | Flagged | — |
| D | — | — | Flagged |
| **Files flagged** | **2** | **2** | **2** |

All three runs agree on one file out of four (25%). Comparing runs in pairs gives six matches out of twelve (50%). A contributes three matches, and the other files each contribute one when both runs leave them unflagged.

[stability.py](stability.py) also runs a control with three copies of run 1. Agreement rises to 100% and the totals stay at `(2, 2, 2)`.

```sh
python3 stability.py
python3 -m unittest -v
```

Requires Python 3.10 or later.

## Replication results

| Java project | Report count CV | Pairwise agreement | All three agree | Gwet’s AC1 |
| :--- | ---: | ---: | ---: | ---: |
| A | 10.2% | 65% | 47% | 0.40 |
| B | 3.8% | 93% | 89% | 0.92 |
| C | 3.9% | 89% | 83% | 0.87 |

These figures come from Table 4 of my BSP4 report. The coefficient of variation (CV) is the sample standard deviation of the report counts divided by their mean. A file can receive several reports, but it counts as flagged once per run.

Gwet’s AC1 adjusts pairwise agreement for chance. If `p` is the fraction of decisions marked “flagged”, the chance agreement is `2p(1 − p)` and AC1 is `(pairwise agreement − chance) / (1 − chance)`.
