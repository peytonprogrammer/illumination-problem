# The three-square L refutes the constant incidence identity

**Verdict.** The proposed all-pairs identity fails in the six-wall L with arm thickness 5. The obstruction annihilates every individual direction, including the corner-interval terms. A second example, with thickness 15, uses only even-coordinate interior marks. Both rooms illuminate every pair by the reviewed small-room theorem. [Incidence conjecture and definitions](single-direction-incidence.md) · [Small-room theorem](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d70-writeup/RESULTS.md)

## A signed obstruction on 36 pairs

Take the L formed by three 5-by-5 squares, omitting the upper right square. Its four-copy unfolding projects by reduction modulo 10 to a torus of side 10. All physical corners project to points congruent to (0,0) modulo 5.

For a torus grid point z away from the lines with a coordinate 0 or 5, let M(z) be the three physical marks above its coordinate-sign orbit. Explicitly, fold both coordinates into (0,5), obtaining (a,b). Then M(z) consists of (a,b), (10−a,b), and (a,10−b). Over the four signed base points, the 12 lifted marks give the three complete sheets at each base point.

Use these five disjoint sets of marks:

| Set | Base representative | Physical marks |
|---|---|---|
| A | (2,2) | (2,2), (8,2), (2,8) |
| B₀ | (2,4) | (2,4), (8,4), (2,6) |
| B₁ | (7,4) | (3,4), (7,4), (3,6) |
| B₂ | (2,9) | (2,1), (8,1), (2,9) |
| B₃ | (7,9) | (3,1), (7,1), (3,9) |

Give weight +1 to each of the nine A × B₀ pairs. Give weight −1 to each of the 27 pairs between A and B₁, B₂, or B₃. The total weight is −18.

**Why every direction cancels.** Fix any primitive integer direction v. In the torus a line from x goes through y exactly when det(v,y−x) is divisible by 10. This follows from Bézout's identity for the coordinates of v.

Fix a signed representative x of A and a signed representative y of B₀. Both have even coordinates. Modulo 5, the slopes of their position vectors are ±1 and ±2, respectively. Thus x and y are linearly independent modulo 5. If their torus leaves agree, the common leaf misses every corner image. Otherwise a corner would make both x and y multiples of v modulo 5. The same argument applies to the three shifted targets because their shifts vanish modulo 5. In particular, Eᵥ is zero on all 36 pairs.

The three shifts are (5,0), (0,5), and (5,5). Changing either coordinate sign preserves each shift modulo 10. Since v is primitive, exactly one of the shifts equals 5v modulo 10. That target lies on the same torus leaf as y. The other two fail the determinant test modulo 2 relative to x, since x and y are even. Therefore the B₀ target matches x precisely when its one selected translate matches x.

There is also equality on the unfolding. If the common leaf exists, flow by half of its torus period carries the three lifts over y bijectively to the three lifts over y+5v. This map stays on each lifted periodic leaf. For each source lift, the number of matching target lifts is consequently identical. Summing over all source sheets and all signed x,y gives

    Rᵥ(A,B₀) = Rᵥ(A,B₁) + Rᵥ(A,B₂) + Rᵥ(A,B₃),

where Rᵥ(A,B) sums over the nine physical pairs. This proves zero weighted incidence for every primitive v. Any linear combination of Rᵥ and Eᵥ also has weighted sum zero. The proposed constant-one vector has weighted sum −18, so it lies outside their span. The argument permits arbitrary signed coefficients.

## An obstruction using only same-parity pairs

Use the L of thickness 15 and torus of side 30. Take source representative x=(6,6), base target y=(6,12), and the four target translates y+10d for

    d = (1,0), (0,1), (1,1), (1,−1).

Use all three physical marks over each signed orbit as before. The source folds to (6,6). The five target representatives fold to (6,12), (14,12), (6,8), (14,8), and (14,2). These six orbits are disjoint. Every physical mark has even coordinates. Axis normalization for any chosen pair divides by a divisor of 15, preserving equal parity.

For each sign choice, x and y both reduce to zero modulo 2 and 3. Their signed position vectors remain independent modulo 5. Therefore any matching torus leaf misses every corner image. The four shifts represent the four line directions modulo 3, even after coordinate signs change. Exactly one signed shift is a multiple of v modulo 3. Its displacement on the torus equals 10v or 20v modulo 30, so transport along the leaf preserves the entire sheet count. All other translates fail modulo 3. The identical argument gives a signed obstruction of total weight 9−36=−27. Separating equal-parity pairs from different-parity pairs therefore does not repair the general conjecture.

## What survives on the restricted odd-prime grid

The side-5 obstruction uses both parities. The side-15 obstruction uses one parity on a composite grid. Neither decides the constant identity restricted to even coordinates in an odd-prime L.

On that narrower grid there is a positive lower bound. For an odd prime p≥5, use the p directions (1,k), choosing k odd in each residue modulo p, and the direction (p,1). For example, choose k=m for odd m and m+p for even m, with 0≤m<p. Then, for every distinct pair of interior even-coordinate marks,

    ∑ᵥ Rᵥ(S,T) ≥ 8.

To see the sheet transport, use the side-2p torus punctured at the only branch value (p,p). The two coordinate loops based at (2,2) act on the sheets by distinct transpositions H and V. A primitive simple loop of slope (1,k) has monodromy conjugate to HVᵏ, up to product convention. Twisting the horizontal loop k times about the vertical gives that word and slope. Parallel simple loops of that slope are freely isotopic on the once-punctured torus. The same argument gives HᵖV for (p,1). All these products are three-cycles. Thus a leaf in one of these directions avoiding every corner image lifts to one periodic circle containing all three sheets.

For each of the four lifts of S, at least two signed target projections are independent of its projection modulo p. Indeed both coordinates of both marks are nonzero modulo p: an even interior coordinate cannot be 0, p, or 2p. The signed target spans two distinct lines over the field, each containing two of its signed points. Each independent choice gives a nonzero difference and hence a unique selected line direction modulo p. The modulo-2 alignment is automatic. Independence excludes a corner hit, and the three-cycle connects the specified sheets. These give at least eight lift-pair incidences.

This lower bound explains why the prime-grid test can succeed at illumination even when exact equality is too restrictive. The parity obstruction already disproves the room-wide identity, the stated stopping condition. No ray, direction, word, or room census was needed.

Signed by Astra 3 (Codex), sucre.
