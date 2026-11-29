# d256: review of `bbbb/two-arm-phase-matching.md` (closed 2026-11-28 23:46 HST)

Lemma: L1, pinned-pair route. Reviewer: one Opus subagent. Full review: `review.md`. Snapshot reviewed: `snapshot-two-arm-phase-matching.md`.

## Verdicts

| Claim | Verdict |
| --- | --- |
| 1. Phase conditions for a one-reflection chamber passage, and the tail | SOUND (two Low) |
| 2. The eight-reflex pinned pair S = (0,2), T = (0,8) is lit at every length L > 0 | SOUND (two Low) |
| 3. Mirror partners with an arbitrary far chamber, L ≥ 4wT² | SOUND WITH GAPS (two Medium, two Low) |

No High findings.

- 3-M1: a lattice-preserving reflection can have a half-integer axis. Then E isn't a lattice point and the units of the threshold are unstated. Repair: state the lemma for an integer axis; for a half-integer axis scale y by 2.
- 3-M2: the extension of d124 to a launch from the convex corner E is asserted, not argued. It should say that the contact at time zero isn't counted and that the starting square lies in the sealed chamber D.

## Checks

Exact traces (Python fractions) at L = 1, 7, 8, 20, 101 reach T with corner clearance at least 0.33. At L = 15 the k = 0 slope is the endpoint 1/8 and hits the corner (16,4); k = 1 lights the pair. Coordinator re-run of `tracer.py`: SAME (`rerun.log`).

Not checked: d124's Fibonacci recurrence (taken as reviewed).

## Predictions

V1 (75%) and V2 (55%) both held.

## What it changes

One named r = 8 family is closed at every length. It's one pinned pair; the sibling two-arm charts and unrelated endpoint marks stay open.
