# d254: five rooms chosen to break "contains A_n implies M symmetric" (closed 2026-11-28 22:52 HST)

Status: COMPUTED on five hand-built rooms, not reviewed. Lemma: L1 (open half B′).

## Outcome

P1 (70%) held. All five rooms have a cell group containing A_n, and M is the full symmetric group on all 20 classes (q from 3 to 6).

| Room | n | Tuples up to relabelling | M on the four classes |
| --- | --- | --- | --- |
| thinL (1×11 strip, cell above the end) | 12 | 120 | S_5, S_5, S_6, S_4 |
| thinT (cell above the middle) | 12 | 240 | S_5, S_5, S_4, S_4 |
| thinJ (cell above the third cell) | 12 | 4,608 | S_5, S_5, S_4, S_4 |
| rect2x5p (2×5 plus a cell) | 11 | 180 | S_3, S_5, S_5, S_5 |
| rect3x3p (3×3 plus a cell) | 10 | 72 | S_4, S_4, S_5, S_3 |

One extra cell takes the strip from M = C6 (d252, cell group D13) to the full symmetric group. The statement now has 17 rooms of evidence, five chosen against it. The stop result isn't met.

## What it doesn't do

It adds no proof step. The missing step is still d99's marked return (Astra, d252).

## Route close

- Avoidable expense: none (2 CPU-s).
- Surprise: none. The prediction held.

## Files

`PREDICTION.md`, `adv.py`, `run.txt`.
