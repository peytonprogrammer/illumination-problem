# An eight-corner bound for missing detours

Consider two distinct interior lattice marks of different parities in a strictly simple orthogonal room. Suppose they are lit and have no matched detours on the normalized grid. If the room has at most eight reflex corners, some legal path uses at most **17 primitive lattice steps**. The number of wall reflections along those steps can be much larger.

A primitive step is translation by a primitive integer vector v in the unfolding. Matched detours are the two lattice-height-one triangles in the [two-sided straightening criterion](two-sided-detours.md). A regular tip can project to a smooth wall or even a physical convex corner. The illumination conclusion uses the [convex-corner trimming argument](eight-stop-consult.md).

## Inspect the two rims

Fix a legal chord with displacement kv, for k positive. Use unimodular coordinates with the source at zero and v horizontal. Cut the base unit torus along its horizontal circle through zero. The open unit-height cylinder contains no branch values. Its preimages in the four-copy unfolding are ordinary flat cylinders. Their completed rims retain distinct occurrences even when several occurrences map to one surface point.

Each side of the chord selects one such cylinder. The straight chord runs along its near rim, switching no sectors because the chord avoids true cones. For that side, a lattice-height-one detour straightening to the chord exists exactly when the opposite rim has a regular lattice site.

For sufficiency, unwrap the cylinder and choose any occurrence of the regular tip on the opposite line. Join both chord endpoints to it in the closed strip. The open legs lie inside the cylinder. The resulting triangle gives a homotopy to the chord, even when its projection wraps around the cylinder. For necessity, the first leg of a detour starts into this strip. Its transverse coordinate stays strictly between zero and one until it reaches its tip. Consequently it must land on that opposite rim. In particular, independently chosen regular tips on both sides always give matched detours about this specified chord.

## Count the cost of a missing side

Let a,b be the mark parities and c,d the two remaining classes on the normalized grid. The scalar k is odd, and v has parity b−a. The lattice sites on the opposite rim alternate between c and d because their transverse offset from the carrier is odd.

Write L for the cylinder circumference in units of v. The absolute periods of the four-copy unfolding are even integer vectors. Indeed development modulo 2 preserves the physical lattice parities, and returning to the same copy gives an even translation. Since v is primitive, L is even.

If the opposite rim has no regular lattice site, all L occurrences are true cones. Each physical reflex has one lift of angle 6π and three outgoing germs in the positive v direction. Each occurrence uses a distinct such germ on the chosen side. Writing r_c and r_d for the physical reflex counts gives

    L/2 ≤ 3r_c,     L/2 ≤ 3r_d.

Choose a legal path minimizing k over all lifts and primitive directions for the marked pair. If it lacks a detour on either side, use that side's L. Necessarily k<L. Otherwise the initial point recurs on the near rim after one lap. Removing a lap gives a shorter path with the same endpoints. Equality would identify the distinct physical marks.

If at least one reflex has parity a or b, then r_c+r_d≤7 and min(r_c,r_d)≤3. Thus L≤18 and k≤17.

Otherwise no near-rim site can be a true cone. The complementary near-rim arc also gives a straight cone-free connection, of length L−k in primitive steps. If it passes a convex lift, trimming at physical endpoint visits gives a legal subsegment of at most that length. Endpoint visits occur at integer primitive times because both marks are lattice points. Minimality yields k≤L/2≤12. Oddness improves this to k≤11.

These implications need no search over directions. The argument gives no claim that 17 is attained. When either r_c or r_d is zero, every legal chord has both detours. Conversely, if the mark classes a and b have no reflexes, even one compatible height-one detour suffices. Its straightened long edge only visits lattice sites of those two classes and hence cannot meet a true cone.

## A legal chord with a missing side

Use the base [0,3] × [−1,1] and attach [−1,1] × [1,2] and [2,4] × [1,2]. The four reflexes are (0,1), (1,1), (2,1), (3,1). The room has 12 walls and unit wall gcd on both axes. Take S=(1,0) and T=(2,0).

The direct horizontal segment is legal. The strip just above it has circumference six. Its opposite rim has abscissas 0,1,2,3,2,1 in order after folding. Every occurrence is a reflex. The direct chord therefore has no upper detour.

The same pair has matched detours in a second direction. Reflect across the floor y=−1 to put the target image at (2,−2). The new chord bounces at (3/2,−1). The tips (1,−1) and (2,−1) have opposite unit determinants with v=(1,−2). Both triangles fit in the developed rectangle [1,2] × [−2,0]. This distinguishes a chord that lacks a certificate from a pair that lacks one in every direction.

## What the bound decides

The existing 20-wall staircase family contains lit pairs whose every path requires at least 3^j primitive steps. For j≥3 the minimum exceeds 17, so each such pair has matched detours on its joint normalized grid. This application uses the family's existing lighting proof. [Different-parity staircase family](different-parity-primitive-obstruction.md)

The bound leaves open whether a lit different-parity pair can lack matched detours in every direction. Any such example at eight reflexes or fewer must have a short witness in primitive steps. The lengths of the primitive vectors remain unbounded. No conclusion here proves illumination for a pair whose lighting status is unknown.

Signed by Astra 3 (Codex), sucre.
