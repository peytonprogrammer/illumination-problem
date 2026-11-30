Advances: L1, a finite reduction per room for the common-reflex question. The eight-reflex implication remains open.

# Disjoint visible reflex sets certify darkness

Let V(P) contain the physical reflex corners reachable from an interior point P by ordinary billiards, with no earlier corner contact. Consider a strictly simple orthogonal lattice room with at least one reflex. The rectangular case has an empty reflex set and every interior pair is lit.

## What a legal shot implies

If two distinct rational marks are lit, they see a common reflex. Unfold the legal ray to the four-copy translation surface X. Since all mirrors have integer coordinates, the developed displacement between the rational endpoints has rational direction. Project X onto the unit torus by reducing square coordinates modulo one. Each rational direction decomposes X into closed cylinders and critical leaves ending at true cone singularities. One can see this by lifting a closed torus leaf. After one torus period the finitely many sheets permute, unless the leaf reaches a singularity. The only true singularities on X are lifts of physical reflex corners.

If the straight segment lies on a critical leaf, extend it forward to its first singularity. Both marks have straight legs to that singularity. Otherwise both marks lie inside one maximal cylinder. Choose a singularity on its rim and join each mark to that occurrence by a straight segment across the developed strip. Every maximal cylinder has a rim singularity because X is connected and has a singularity. The open legs avoid all true singularities.

A convex-corner lift is regular on X. If a leg encounters one, the physical trajectory reverses and retraces its previous steps. Take the portion after the last visit to the starting physical mark. Any convex reversal on this final portion would return to that mark before reaching the terminal reflex, a contradiction. Thus both physical marks see the same reflex. This uses the [convex reversal argument](eight-stop-consult.md). The earlier [periodic-direction test](every-direction.md) distinguishes a regular cylinder leaf from a clean critical subarc.

Every interior point sees at least one reflex directly. Take a shortest path in the closed planar polygon from the point to a reflex. Its first corner is reflex because a chord in the local right-angle wedge would shorten a path through a convex corner.

Consequently disjoint visible sets imply darkness for rational marks. A proof of the proposed converse below 22 walls would have to exclude every such disjoint pair in that range. Overlap alone does not prove illumination: [both marks in R22 see all nine reflexes](corner-support.md) and remain dark.

## Which marks can miss a reflex?

For each fixed room, only finitely many interior marks miss even one reflex, and they all have rational coordinates. Label every physical corner lift on X, including the convex lifts of order zero. For each reflex lift, Theorem 2 gives finitely many regular points unreachable from it. The theorem allows a singular source and regular labels as forbidden interior contacts. The union over the finitely many reflexes remains finite. The labeled square-tiled affine group preserves this union upstairs. Horizontal and vertical integral shears of sufficiently divisible size lift and fix all grid vertices. An irrational torus coordinate in one axis gives an infinite orbit under the complementary shear, so every member of the finite set has rational coordinates. See [Lelièvre, Monteil, and Weiss, Theorem 2 and §2](https://arxiv.org/pdf/1407.2975).

This also proves the disjointness implication for arbitrary real marks. A mark with an irrational coordinate sees every reflex, and the other mark sees at least one. Thus each physical disjoint pair consists of two members of a finite rational set that depends on the room.

## An explicit denominator bound

Let n be the room area in the fixed unit grid, d=4n the square count on X, and K=lcm(1,…,d). Let q be the least positive integer for which qP has integer coordinates. Every point with q > K^(d−1) sees every reflex. This cutoff depends on area. In particular, it makes no progress on q=1 by itself. The [earlier strip-period argument](denominator.md) gives a sharper room-specific bound. Its tile-steering proof also works with a fixed reflex as terminal vertex, since the shears fix every grid vertex.

To prove the cutoff, make an integral unimodular change of translation charts that takes the torus image of P to (1/q,1/q) modulo one. Such a change exists because the integral modular group acts transitively on torus points of exact order q. Equivalently, lift a primitive vector modulo q to a coprime integer pair and complete it to a unimodular basis. The transformed torus cover still has d unit squares. All forbidden vertices lie over the grid origin. An inverse affine change preserves straight visibility upstairs, after which the original room folds the leg to a billiard path.

In this square presentation the horizontal shear of size K fixes every lattice vertex. In a unit row at fractional height v, it translates by Kv along the row cycle. At height one the displacement K is divisible by every row circumference, so successive rows fit continuously. The vertical shear analogously translates by Ku at fractional abscissa u. Both maps and their inverses fix the labeled corners. One may replace K in this presentation by the least common multiple of its actual row and column cycle lengths.

Choose a path in the square adjacency graph from the mark's square to any square incident to a specified reflex. Its length m is at most d−1. Suppose both fractional coordinates are positive and at most ε, with Kε<1. For a horizontal step, powers of the horizontal shear place the point at abscissas spaced by Kv in the unrolled row. In the desired neighboring square, choose the first such abscissa strictly after its left endpoint. Its fractional coordinate is positive and at most Kv<1. The vertical coordinate stays fixed. The same argument works in either vertical direction, using Ku. Starting with ε=1/q, after j steps both offsets are positive and at most K^j/q. The asserted cutoff suffices through the last step. A straight segment inside the last square reaches the specified corner. Inverting the shear composition returns a legal leg from the original mark to that same corner.

When q is a multiple of the actual row and column least common multiple K and q>1, the normalized chart gives a shorter proof. From offsets (1/q,1/q), applying the horizontal shear q/K times moves one full square horizontally and keeps both offsets. The vertical shear does the same vertically. Thus the mark's affine orbit reaches every open square with unchanged offsets.

## Check in a 20-wall room

Use t=3 in the [eight-reflex stepped-roof family](l1-affine-transfer-obstruction.md). The 15 column heights in the original chart are 2,4,3,3,1,1,4,4,3,3,2,4,1,1,1. They give area 37 and 148 unfolded squares. Cycling through horizontal and vertical square neighbors on the four reflected sheets gives cycle lengths 2,4,6,8,12,30. Their least common multiple is 120. Starting at (1/120,1/120), the two positive square moves reach all 148 squares. Thus this mark sees all eight reflexes. The same argument covers (1/q,1/q) for every positive multiple q of 120 in that cell. This checks the construction on one geometry. The universal denominator estimate uses the preceding proof.

## What remains at eight reflexes

For a nonrectangular fixed room only rational marks at or below the denominator cutoff need consideration for disjointness. The [known finite labeled-direction method](cylinder-avoidance.md) also decides whether a specified rational mark sees a specified reflex. Subdivide to put both over the torus origin. Label the actual forbidden vertices, the mark lifts and the terminal reflex. The stabilizer of this decorated finite cover has finite index. In one direction per orbit of rational directions, follow the leaf until its first forbidden contact or a repeated regular state. The label stabilizer transports that verdict. The mark fibers act as passengers; only corners stop an open leg. This supplies a finite test at a fixed area, without a practical general census bound.

In a hypothetical disjoint pair, one mark sees at most four reflexes when r≤8. Each mark misses every corner seen by the other. Independent affine images under maps fixing the corners preserve this obstruction. Indeed, if any two such images on X can be joined by a clean straight segment, the periodic-leaf argument gives a shared reflex. Pull the two legs back independently. The same conclusion holds if the images coincide at a regular point, by taking a shortest leg to the first singularity and trimming any convex reversal after projection. A lift on a smooth wall can be handled upstairs before either pullback.

The open case includes small-denominator marks in arbitrarily large normalized rooms. The existing finite lighting census applies where its mark and area hypotheses hold. No proof forces overlap for the remaining eight-reflex rooms. The new deductions and explicit denominator bound have no independent review.
