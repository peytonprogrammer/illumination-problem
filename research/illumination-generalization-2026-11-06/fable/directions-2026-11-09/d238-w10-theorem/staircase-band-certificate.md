**Prediction before calculation.** I expect at least one staircase-band placement to require reversals on both axes as its connecting strip narrows.

# Staircase band certificate and stop result

**Decision, 2026-12-01.** Mask 5964, at ranks `(1,6)` and `(6,1)`, hits the thin-passage stop rule. An integral family excludes every chord monotone in either coordinate, with arbitrary winding. Any connecting path must reverse both velocity components somewhere along its route. The argument leaves lighting by such a path open.

## A terminal-gate obstruction on mask 5964

Use the d169 canonical frame, with rows `#.../###./..#./..##` from top to bottom. On both axes take the five supporting levels

    0, 4m, 8m, 8m+1, 16m+1,     m a positive integer.

Write A = 8m+1 and s = 4m−1. Place S = (s,A) and T = (A,s). Both are interior: S lies inside the shared region of the top two rows, and T is its transpose. They have precisely the stated doubled ranks. The rows form a single simple polygon. Consecutive rows overlap on a positive interval, and each exterior boundary is a staircase without self-contact. The horizontal strip of height one meets the vertical strip of width one along the unit opening at y = 8m. Each strip has normalized thickness 1/(16m+1). [D169 word and mask ledger](../d169-review-d15r3/checks.log)

**Downward sweep.** Orient a y-monotone path from S to T. Its absolute slope λ = |dx/dy| stays constant. The first unit of descent, from y = A to y = 8m, lies in a row with x-span [0,A]. The next row admits passage only at x in [A−1,A]. For a folded interval of width A, the preimages of this closed gate are precisely the points within one of an odd multiple of A. Hence

    dist(s ± λ, A + 2Aℤ) ≤ 1     for some sign.

Trace the final unit backward from T to y = 4m. The bottom row has x-span [A−1,2A−1], also of width A. In coordinates based at its left wall, T starts at 1. The gate into the next row is [0,1] in these coordinates. Hence

    dist(1 ± λ, 2Aℤ) ≤ 1         for some independent sign.

On the circle of length 2A the first condition puts λ within one of ±(A−s) = ±(4m+2). The second puts it within one of ±1. The minimum distance between the two sets of centers is 4m+1, greater than the combined radii of two. Even allowing every gate endpoint, the two necessary conditions are incompatible. This argument includes all signed terminal images and makes no assumption about reflections between the gates.

**Horizontal sweep.** Transposing the coordinates preserves the entire room and exchanges S with T. Transposing and reversing an x-monotone chord would therefore give the excluded downward chord. At m = 1 the levels are (0,4,8,9,17), and the marks are (3,9) and (9,3). The terminal centers are ±6 and ±1 modulo 18, with minimum separation five. This named example already triggers the stop. [Stacked-hall terminal-gate test](stacked-hall-certificate.md)

## Finite residual list

D169 certifies 1,487 of the word's 1,539 position-type pairs. The following table names the other 52. Each integer parameter runs through its inclusive range independently. The pair order is upper mark first. Write x₀ = y₀ = 0 and index the increasing support levels separately on each axis.

The last column specifies the horizontal openings from the highest interface to the lowest, using x-index intervals: [1,2] means [x₁,x₂]. For each named pair, the clearance obligation is to connect the specified marks through every intervening opening, for all positive gaps and every allowed mark offset. Use the interfaces strictly between the endpoint heights; a mark on an interface is the actual endpoint there. Each crossing must clear the reflex endpoints. A smooth shared-wall reflection is legal. Any extra crossings on a returning path must also be legal. The intervals specify physical openings, without assuming a single winding can clear them all.

| Mask | Upper and lower ranks | Count | Openings from top to bottom |
|---|---|---:|---|
| 94 | (1,i), (j,1), i=3..5, j=3..5 | 9 | [0,1], [1,2] |
| 764 | (1,7), (5,j), j=1..3 | 3 | [0,1], [0,2], [2,3] |
| 726 | (1,i), (j,1), i=5..7, j=3..5 | 9 | [0,1], [1,2], [1,2] |
| 766 | (1,7) to (j,1), j=3..5, or to (5,i), i=2..3 | 5 | [0,1], [0,2], [1,3] |
| 5112 | (1,7), (7,j), j=1..3 | 3 | [0,1], [0,2], [3,4] |
| 5964 | (1,i), (j,1), i=5..7, j=5..7 | 9 | [0,1], [2,3], [2,3]. The i=j=6 family requires reversals on both axes. |
| 6140 | (1,7) to (j,1), j=5..7, or to (7,i), i=2..3 | 5 | [0,1], [0,3], [2,4] |
| 14334 | (i,7), (7,j), i=1..3, j=1..3 | 9 | [0,2], [0,3], [1,4] |

These are all-length obligations. Previously certified metric subfamilies retain their coverage. The 5964 obstruction excludes one-pass certificates for the whole word; it supplies no dark pair. [D169 residual ranks](../d169-review-d15r3/checks.log) · [D238 ledger and prior coverage](README.md)
