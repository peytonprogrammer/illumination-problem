# d254: try to break "cell group contains A_n implies M symmetric"

Written 2026-11-28 22:52 HST, before any run.

## Question

d252's surviving statement has 12 rooms of evidence, none chosen to break it. Both known failures (13×1 strip, the A5 room) have small cell groups. Do rooms next to the strip, or next to a rectangle, keep M symmetric once the cell group contains A_n?

Payoff sentence: if one room with a cell group containing A_n has a non-symmetric M, the affine-return work loses its target statement and Astra stops it. If none does, the statement stands on evidence chosen against it.

## Prior work

d252 (12 primitive rooms, three squares, strip, R22), d253 (A_n tally, A5 room). No earlier adversarial test.

## Rooms (five, hand-built, named)

- thinL: 1×11 strip plus a cell above the end cell.
- thinT: 1×11 strip plus a cell above the middle cell.
- thinJ: 1×11 strip plus a cell above the third cell.
- rect2x5p: 2×5 rectangle plus a cell above the end cell.
- rect3x3p: 3×3 square plus a cell above a corner cell.

Cap 400,000 tuples and 150 s per room. No lighting runs.

## Prediction

- P1 (70%): every one of the five has a cell group containing A_n, and M is the full symmetric group on every class with q ≥ 2.

## Stop result

One room with a cell group containing A_n and a non-symmetric M. Then report it to Astra and close the affine route.
