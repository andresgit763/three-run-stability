# Does a code review tool flag the same files every time?

A code review tool checks the same four files three times. It flags two files on every run. The totals look perfectly stable. Follow file B across the table.

| File | Run 1 | Run 2 | Run 3 |
| :--- | :---: | :---: | :---: |
| A | Flagged | Flagged | Flagged |
| B | Flagged | — | — |
| C | — | Flagged | — |
| D | — | — | Flagged |
| **Files flagged** | **2** | **2** | **2** |

A dash means the tool checked the file and left it unflagged. Only **one of four files** got the same decision every time. This small example uses invented data so you can check the arithmetic by hand.

## What prompted this example

In **BSP4**, my undergraduate replication study, I examined a tool that uses a language model to flag potential problems in source files. I also compared three runs of the tool under the same configuration on each of three Java projects.

On **project A**, the standard deviation of the report count was 10.2% of its mean. But **53% of files** switched between flagged and unflagged at least once.

| Study results | Report count CV | Run pairs agree | All three agree | Gwet’s AC1 |
| :--- | ---: | ---: | ---: | ---: |
| Project A | 10.2% | 65% | 47% | 0.40 |
| Project B | 3.8% | 93% | 89% | 0.92 |
| Project C | 3.9% | 89% | 83% | 0.87 |

These are rounded results from Table 4 of the replication report. The first column of numbers describes report volume. The others compare one yes/no decision per file per run, even if a file received several reports. Consistent decisions can still be wrong.

## Try it

Run from the repository root with Python 3.10 or later. The code uses the standard library.

```sh
python3 stability.py
python3 -m unittest -v
```

[stability.py](stability.py) compares the four-file example with a control that repeats the first run unchanged. Both give counts of `(2, 2, 2)`. The share of files with three identical decisions rises from **25% to 100%**. The script runs on the example only. The study's individual file records are private.

## How to read the measures

- **Count CV** is the sample standard deviation of the counts divided by their mean. The example counts flagged files. The function returns `None` if every count is zero.
- **Run pairs agree** compares runs 1–2, 1–3 and 2–3 for each file. File A contributes three matches and each other file contributes one. That gives six matches out of twelve, or **50%**.
- **All three agree** counts a file once if all three decisions match, including three negative decisions.
- **Gwet’s AC1** adjusts pairwise agreement for chance. For binary ratings, the chance term is `2p(1 − p)`, where `p` is the share of all decisions that were positive. AC1 equals `(pairwise − chance) / (1 − chance)`.

The [tests](test_stability.py) check all eight ways three yes/no decisions can combine. They also check that the code matches files by ID and rejects missing decisions instead of silently counting them as negative.
