Advances: L1. A quotient with off-class regular counts (2,1,1) permits five residual areas below 22 walls. Direct visibility already fails in this class.

# Four regular points away from the marked parity

Use the hypotheses of the [three-point theorem](sparse-regular-fibers.md). The room is strictly simple and orthogonal, and both wall-length gcds are one. Two distinct interior lattice marks have parity a. The room has at most eight reflexes. The doubled room factors through a quotient of degree m>1 over the unit pillowcase. Change the three off-class degree-two counts to 2,1,1 in any order. The marked fiber may be empty of degree-two points.

**Conclusion.** A dark pair under these hypotheses requires area 24, 25, 30, 35, or 40. In each remaining branch, all four physical edge moves descend to the quotient. Their compulsory adjacencies divide the room into copies of one piece with 5, 6, 10, or 12 cells. A 16-wall example of area 30 shows that the marks need not see one another directly. A prescribed reflected path lights that example. Illumination throughout the five areas remains open under these hypotheses.

## Area restriction

Write k for the inner covering degree and z for the number of degree-three points of the quotient. The area is km. Normalization and the corner budget give 1≤kz≤8. Riemann–Hurwitz gives 2m−2−2z degree-two points, of which four are off-class. The marked fiber alone therefore requires 2(2m−6−2z) sheets. Thus 3m≤4z+12. When z≥3 the area is at most (8/z)(4z+12)/3≤64/3. The area is integral, and the [existing census](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d206-review-census-a21/review.md) covers it.

For areas above 21, the nonnegative fiber counts for z=1,2 leave the following table. The row order within each profile starts at the marked class, then the off-class with two regular points. Exponents denote repeated cycles.

| m | z | k | Four cycle types |
|---|---|---|---|
| 4 | 1 | 6, 7, 8 | (3,1), (2²), (2,1²), (2,1²) |
| 5 | 1 | 5, 6, 7, 8 | (2²,1), (2²,1), (3,2), (2,1³) |
| 6 | 2 | 4 | (2²,1²), (2²,1²), (3,2,1), (3,2,1) |

In degree four each marked lift has local degree two upstairs. Its image cannot belong to the degree-three cycle. All eight cells incident to the two interior marks must therefore lie in the single block fixed by the marked permutation. The two four-cell sets are disjoint because the marks are distinct and have the same parity. Thus k=8 and those eight cells fill their block. The [reviewed eight-sheet theorem](eight-sheet.md) gives direct visibility.

## Why all remaining quotients descend to the physical edge moves

The oriented monodromy acts as S₅ or S₆, respectively. The [exact checker](four-regular-quotient.py) fixes the marked permutation, enumerates the next two, and obtains the fourth from the product relation. It retains exactly 48 transitive triples in degree five and 1,536 in degree six. All generate the full symmetric group. In degree six k=4. The support-count proof from the three-point theorem therefore implies uniqueness of the block system and descent of every edge move.

In degree five, consider one physical edge involution incident to the parity with local type (3,2). It normalizes the oriented monodromy and conjugates this pole permutation to its inverse. The mirror image of the original partition is another invariant five-block partition with the same type at this pole.

Take one of its blocks on the two-cycle. Its cells cannot lie in a block on the original three-cycle. Such a cell would have a cycle length divisible by both two and three. Every physical cell has cycle length at most three around a pillowcase pole. Hence this block meets at most two original blocks. If it met two, the S₅ action on the original partition would produce all ten two-element supports. The other partition has only five blocks. It follows that the block meets just one original block, and equal block sizes force equality. Transitivity then identifies the two partitions. This one odd edge move and the even-word monodromy generate the full edge group. All four edge moves consequently preserve the partition.

The [component construction](sparse-regular-fibers.md) now applies. Up to label changes, there are 16 transitive physical edge actions in degree five and 40 in degree six consistent with the local types. These counts allow actions without a valid room realization. The four root parities exhaust compulsory component placements for each action. Consistent components have 5 or 10 cells in degree five and 6 or 12 in degree six. Each component contains zero, one, or two interior sites of parity a. Two adjacent components are reflections across their joining edge, by propagation of every compulsory neighbor. Connectedness makes all components congruent. Thus the area-24 case uses either two 12-cell or four 6-cell pieces.

## A reflected path becomes necessary

Use the ten-cell piece consisting of [-3,1] × [1,3], [0,1] × [0,1], and [-3,−2] × [3,4]. Join its two reflected copies across y=0 and y=4. Each copy shares one boundary segment of unit length with the central piece. There are no other contacts. This gives a strictly simple room of area 30. The checker verifies the five-block quotient on every cell edge, both normalization conditions, and six reflex corners.

Take S=(−2,2) and T=(−2,−2). Both are interior even-even sites. Their segment passes through (−2,0), outside the room. From S, launch with velocity (5,−2). The ray hits the vertical walls at (1,4/5), (0,2/5), and (1,0). The third wall hit, on the seam, sends it along the reversed mirror image of its first half. The remaining contacts are (0,−2/5) and (1,−4/5) before T. All five contacts are smooth. The checker tests every interval and grid crossing using rational coordinates.

For a reflected pair this construction suggests a smaller target. If a ray reaches an end of the shared segment on a smooth wall perpendicular to the segment, the reflected reverse path reaches the mirror mark. This works locally across the two reflected pieces when the initial leg stays in its piece. Other endpoint placements require their own argument.

## First test for the two-piece area-24 branch

In a realization by two reflected components, the shared axis supports each component. Its intersection with the closed piece consists of the exposed cell edges on that supporting line. Two separated intervals give a missing point between interior points of the reflected room's axis, contrary to the axis lemma. Thus only a single interval can occur.

For every twelve-cell component above, test its four supporting lines with a single interval. For every interior marked-parity point, test the perpendicular segment to the open seam and the straight segments to its two endpoints. Check interior grid crossings and intervals in the component exactly. Reaching a seam endpoint gives one smooth reflection in the assembled room followed by the reversed mirror path. The 144 incidences count actions, root parities, sides and marks, with symmetry repetitions. Of these, 48 pass the endpoint test; 96 pass neither test. These 96 are unresolved incidences under this limited construction. The count makes no claim about distinct rooms or dark pairs.

## Research decision

Start with the two-piece, area-24 branch. Distinguish marks on the shared axis from interior marks of the pieces. The existing axis theorem settles pairs with both marks on the axis. For the unresolved mirror-related pairs, try to reach a smooth seam endpoint after a reflection inside the component. A failure of that sufficient test leaves illumination undecided. The five-area restriction and the degree-five descent are new deductions without independent review. No larger room or direction census was run.
