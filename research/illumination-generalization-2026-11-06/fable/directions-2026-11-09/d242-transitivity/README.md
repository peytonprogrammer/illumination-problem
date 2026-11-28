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
