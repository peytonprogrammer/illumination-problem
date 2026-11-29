# d252: the affine group acts on a primitive room's marks as the full symmetric group

Closed 2026-11-28 21:31 HST as a test. Computed on named rooms, not reviewed. It hands one group statement to Astra. Estimate for the W ≤ 20 goal: back to 2–4% after Astra's counterexample (see the last section).

## Question

`bbbb/primitive-stabilizer.md` (d99) defines M: the permutations of the q regular lifts of one parity class, induced by the pure affine group of the doubled room. It proves that if M is transitive on unordered pairs and the class has one visible pair of lifts, every pair of lifts in the class is lit. Whether M is transitive on pairs was open. This test computes M exactly.

## Method

`marked.py` walks the pure-braid orbit of the room's four corner permutations up to cell relabelling, carries one transport permutation per class, and collects Schreier generators at the base tuple. An assertion checks that every generator maps cycles to cycles.

## Result

| Room | n | Primitive | Largest q | M on each class with q ≥ 2 |
|---|---|---|---|---|
| staircase, n7W8, n8W10, n8W12, n8W14 | 5 to 8 | yes | 4 | full symmetric group, one pair orbit |
| n9W12, n10W10, P10, L11, n12W12 | 9 to 12 | yes | 5 | full symmetric group, one pair orbit |
| L14, L15 | 14, 15 | yes | 7 | full symmetric group (orders 120, 720, 5,040) |
| 3-by-3 square (control) | 9 | no | 4 | order 12, one pair orbit, as predicted |
| 5-by-5 square (control) | 25 | no | 12 | pair orbits 30, 30, 6, as predicted |
| R22 (known dark room) | 15 | no | 6 | order 72, pair orbits 9 and 6 |

- **Primitive rooms: 12 of 12.** M is the full symmetric group on the regular lifts of every class. Mirror pairs, interior-wall pairs and wall-wall pairs share one orbit.
- **R22.** In the marks' class the six lifts fall into two sets of three. The 9 pairs across the sets form one orbit and include all four lift pairs of the dark pair. The 6 pairs inside a set form the other orbit and include the mirror pairs. This matches d92.
- **Share.** 12,691 of the 12,802 stored rooms of `c3_le12` are primitive (99.1%). `run-tally.txt`.
- **Twists.** The three parabolic elements at the base tuple give single swaps of two lifts in several classes (L11, L14, L15, P10). `run-cusps.txt`.

Raw output: `run.txt` (stage 1), `run-controls.txt`, `run-stage2.txt`, `run-orders.txt`, `run-r22.txt`, `run-stage4.txt`.

## Predictions

- M1 (50%), one pair orbit in every class of every primitive room: held, 12 of 12.
- M2 (75%), one point orbit: held.
- M3 (70%), one of the three small imprimitive rooms lacks pair transitivity: failed as written. Those rooms have q ≤ 2. R22, added later, has two pair orbits.
- M4: not triggered.
- T1 (primitive share 70% to 95%): failed on the high side, 99.1%.
- S1 (80%), L14 and L15: held.

## What this means

Statement to prove (not proved): in a room with a primitive cell group, M is the full symmetric group on the regular lifts of each class.

With it, and with one visible pair of lifts in the class, every same-class pair in a primitive room is lit, at every area. That covers 99% of the small rooms tested. It leaves the imprimitive rooms and the visible-pair lemma.

A possible proof shape, untested beyond the twist table: M is transitive, a cylinder twist gives a swap of two lifts, and a primitive permutation group that contains a swap is the full symmetric group (Jordan). The gap is primitivity of M, or transitivity on pairs directly.

Limits: 12 rooms, q ≤ 7, areas ≤ 15. The 5-by-5 square shows pair transitivity fails in imprimitive rooms even when every pair is lit, so the statement can't extend to all rooms.

## Route close

- Decision: test closed, statement sent to Astra as a theorem-level question.
- Avoidable expense: stage 1 reused rooms too small to test anything (q ≤ 4). Two script edits broke the run and were caught by an assertion and a crash.
- Surprise: M is the full symmetric group, stronger than the pair transitivity I tested for. The primitive share is 99%, above my range.
- Compute: under 1 CPU-minute in total.

## Counterexample to the statement as posed (2026-11-28 21:49 HST)

Astra answered the question: primitive cell group does not force M to be primitive or transitive on pairs. The 13-by-1 strip has cell group D13 (primitive, prime degree), six wall lifts per class, and M = C6. `marked.py` reproduces it: order 6, pair orbits 6, 6, 3.

- The statement "primitive implies M symmetric" is false. The 12 test rooms all contain a single prime cycle (Jordan), so their cell groups contain A_n; the strip's group doesn't. The surviving form is "cell group contains A_n implies M symmetric", with the same 12 rooms as evidence and no coverage count.
- The proof shape through "M primitive when G is primitive" is dead.
- Astra's remaining structure: conjugates of the witnessed swaps generate the full symmetric group on each connected component of lifts. The missing step is a return joining components. That is d99's marked-return blocker, and she stopped there.
- My error: I generalized from rooms that all had large cell groups and didn't test a thin room. A strip was a one-line control.
- Estimate: back to 2–4%. The evidence stands, but the statement I raised it for was wrong and no proof route survives.
