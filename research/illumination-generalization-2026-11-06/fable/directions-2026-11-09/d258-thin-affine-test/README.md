# d258: thin rooms keep the affine action full

Date: 2026-11-29. Computed on 5 hand-built named rooms, not reviewed. About 1 CPU-minute.

## Question and payoff

d252's surviving statement: if a room's cell group contains A_n, the pure affine group acts on the regular lifts of each parity class as the full symmetric group (M = Sym). With the visible-pair lemma (`qclass-closure/bbbb/primitive-stabilizer.md`, reviewed by d99), a proof would light every same-class interior pair in every primitive room with n >= 73 and r <= 8. Primitive rooms with n >= 49 have cell group containing A_n (d81, reviewed).

The 13-by-1 strip broke the earlier "primitive implies Sym" form. Thin arms are therefore the likeliest place for the surviving form to fail. See `PREDICTION.md`.

## Method

`thin.py` reuses `d252-marked-affine-action/marked.py` unchanged. It checks primitivity with `fp.all_partitions` and finds a Jordan prime cycle (a power of a random word that is a single p-cycle, p prime, p <= n - 3). Primitive plus such a cycle means the cell group contains A_n. Output: `run.txt`.

## Result

| Room | n | Contains A_n | Tuples up to relabelling | M on each class |
|---|---|---|---|---|
| 13-by-1 strip (control) | 13 | not shown (no Jordan cycle) | 14 | C6, three pair orbits (reproduces d252) |
| 2x2 box, arm 9 | 13 | yes (p = 2) | 126 | full symmetric, q = 5, 6, 6, 5 |
| 2x2 box, arm 11 | 15 | yes (p = 2) | 168 | full symmetric, q = 6, 7, 7, 6 |
| 3x2 box, arm 10 | 16 | yes (p = 3) | 336 | full symmetric, q = 7, 7, 6, 8 |
| 3x3 box, arm 8 | 17 | yes (p = 11) | 756 | full symmetric, q = 8, 8, 6, 8 |

Prediction (55% that some thin-arm room fails): failed. 4 of 4 rooms, 16 of 16 classes, one pair orbit each.

## What this means

The surviving statement now has 16 rooms of evidence, including the thin rooms most like the strip. Adding one 2x2 box to a strip is enough to change M from C6 to the full symmetric group.

The orbits are small (126 to 756 tuples). The step Astra stopped at, a return that joins two swap components, can be read off these orbits directly.

## Route close

- Surprise: thin arms don't shrink M once the cell group contains A_n. My prediction leaned the other way.
- Avoidable expense: none; sympy was missing, and a 10-line Jordan test replaced it.

## Follow-up, 2026-11-29 02:45 HST

`small.py` reruns Astra's two small rooms from `giant-swap-bridge.md`. Output in `small.txt`: fork6 has cell group order 720 and M of order 3; cap7 has cell group order 5,040 and M of order 6 on each interior class. Both M act transitively on the 3 unordered pairs. The full-symmetry target is false in general; Lemma H (d14) is the remaining target.
