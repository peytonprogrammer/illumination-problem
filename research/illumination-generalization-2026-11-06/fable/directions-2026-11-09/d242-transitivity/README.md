# d242: transitivity and wall marks (2026-11-28 08:27 HST)

Advances: L1 (tests of "dark exactly when certificate"; no lemma claimed). Daniel asked for new ideas from first principles: what must be true, and what happens if not.

## First-principles chain

1. In each lattice direction class (cusp), "on one strand" is an equivalence relation on same-class regular lattice points. Lighting is the union of these finitely many equivalence relations.
2. **TR (must be true if certificates are the only cause of darkness):** lighting is transitive on same-class regular lattice points. If S lights X and X lights T, a certificate can't separate S from T.
3. **Split:** goal = TR + connectivity. Connectivity is the cheap half: two interior points two units apart on an axis always light each other, so chambers are connected by trivial moves. Astra's large-prime L-room needs chords of at least 2p steps, but its relay chain uses only two-unit moves. TR therefore carries all the arithmetic.
4. **If TR fails anywhere:** some dark pair has a relay point, so it has no certificate, and "dark implies certificate" is false.
5. Prior-work check (RESULTS.md, PROGRAM.md, bbbb by concept): d14 refuted transitivity of x-lit (one fixed off-class). I found no note on transitivity of full lighting, and none on the split. Asked Astra for the closest earlier note.

## Pilot (named rooms, bounded tracing; predictions in PREDICTION.md)

`pilot.py`: all same-class regular lattice points, interior and smooth-wall. Rays along a wall from a wall mark are skipped.

| Room | Same-class pairs | Unreached | Certificate-disjoint | Mismatch | Relay triples |
|---|---|---|---|---|---|
| 22-wall room (area 15) | 8 | 4 | 4 | 0 | 0 |
| Fold row 1 (area 14, W 24) | 1 | 0 | 0 | 0 | 0 |
| Fold row 2 (area 14, W 24) | 1 | 0 | 0 | 0 | 0 |
| Hand-built staircase (area 5, W 10) | 1 | 1 | 1 | 0 | 0 |

P1, P2 and P3 held. In the 22-wall room the lighting classes are {S, (3,−2)} and {T, (1,0)}; it has a wall–wall dark pair.

## Surprise: a 10-wall room with two dark wall points

Cells (0,0), (1,0), (1,−1), (2,−1), (2,−2). Marks (1,1) and (3,−1), both smooth-wall points of class (1,1). Every lattice point of another class is a corner (7 convex, 3 reflex). A chord between same-class lattice points meets an off-class lattice point after one primitive step, so every chord from either mark stops at a corner. This is a proof, not only the bounded trace (B = 80, K = 16).

Consequences:
- The interior hypothesis in the goal is essential. The 8-versus-9 step is where interior marks enter: an interior mark's four axis neighbours can't be convex corners.
- Wall marks give dark pairs far below 22 walls. That is a supply of dark examples for testing "dark implies certificate" and TR, where interior marks give one example.
- Not checked: whether an earlier note already records dark wall marks (d10–d12 review says Proposition R4 is false for smooth wall marks).

## Next test (needs Daniel's approval: ray tracing across the census lists)

Run the certificate test and bounded tracing with wall marks on the d236 and d237 lists (1.38M discs, area ≤ 16). Prediction to record before the run: every unreached pair is certificate-disjoint (80%); at least 1,000 dark pairs with a wall mark at W ≤ 20 (70%). Stop result: one unreached pair without a certificate goes to Astra's exact decider; if it is dark, "dark implies certificate" is false.

## Census run with wall marks (2026-11-28 08:37 HST; approved by Daniel)

Advances: L1 (evidence for "dark exactly when certificate" with wall marks). No lemma is claimed.

**Scope correction.** The request to Daniel said "1.38M rooms on the d236 and d237 lists". That was wrong. The d236 list holds only non-embedded discs (TOUCHING and OVERLAP), so the test skips all 552,166. The d237 list holds 634,779 embedded rooms, all with W in {22, 24, 26} and area ≤ 16. No file lists the embedded rooms with W ≤ 20 (9,460,065 through area 16, per d236 raw-counts.tsv). As a partial W ≤ 20 check, the run also covers an existing d9 list, `d9-census-w22/runs/partA/post/c3_le12.plain` (12,802 rooms, area ≤ 12; a d9 subset whose selection rule "c3" isn't documented here).

**Method.** `census_wall.py`: certificate test on the canonical partition for every same-class pair of regular lattice points, then tracing at (B, K) = (12, 6), (40, 12), (100, 20). Certificate pairs get the largest bound with along-wall rays allowed.

| List | Rooms | Pairs II / IW / WW | Dark pairs (all certificate) | Reached certificate pairs | Unreached without certificate | Relay triples | CPU |
|---|---|---|---|---|---|---|---|
| d237 embedded, W 22–26 | 634,779 | 62,303 / 2,049,664 / 3,290,678 | 4, all in the 22-wall room (1 II, 2 IW, 1 WW) | 0 | 0 | 0 | 10 min |
| d9 c3_le12, area ≤ 12 | 12,802 | 366 / 22,416 / 87,984 | 42 in 14 rooms: 8 WW at W = 12, 4 IW at W = 16, 20 IW and 10 WW at W = 22 | 0 | 0 | 0 | under 1 min |

Every pair without a certificate was reached by B = 40. Files: `full-d237.*`, `c3le12.*`, `c3_le12.jobs.txt`.

**Predictions.** C1 held (on d237; that list is filtered to rooms with an interior pair). C2 held. C3 held. C4 held. C5 is untested: the W ≤ 20 list doesn't exist. The subset shows 12 dark pairs with a wall mark at W ≤ 20.

**What it shows.**
- "Dark exactly when certificate" and TR hold with wall marks on every room tested. Dark here means certificate plus no chord to B = 100; Astra's tr-split.md argues the certificate proof extends to smooth wall marks (unreviewed).
- A dark pair with one interior mark exists at 16 walls: cells (1,0), (0,1), (1,1), (1,2), (2,2), (1,3), (2,3), (0,4), (1,4), (1,5); wall mark (2,1), interior mark (2,3). It is the 10-wall staircase doubled across a wall. So a W ≤ 20 proof must use that both marks are interior.
- Certificate thresholds seen: 10 walls (wall–wall, staircase), 16 (wall–interior), 22 (interior–interior). Astra's tr-split.md claims proofs of the first two as certificate minima (unreviewed; no review planned, because the goal concerns interior pairs only).

**Prior work found after the run.** d60-fh-star-test "Extension: smooth wall marks" already records the four certified dark pairs of the 22-wall room. The W ≤ 20 wall-mark examples and the census-wide check are new.

**Avoidable expense.** I described the lists to Daniel without opening the d236 list. One `head` would have shown it has no embedded rooms.

**Open (needs Daniel's approval: re-running the enumerator).** The same test on all embedded rooms with W ≤ 20. Through area 13: 283,714 rooms, forecast under 10 CPU-minutes. Through area 16: 9.46M rooms, forecast about 160 CPU-minutes, over the 120-minute gate.
