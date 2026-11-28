Advances: L1. Full transitivity asks whether each connected component of the lighting graph is a clique. It leaves a second geometric obligation. For regular wall marks, the minimum FP wall counts are 10 (wall–wall) and 16 (wall–interior).

**Prior work and logic.** Fix one adapted grid and one parity for the whole triple. Include the diagonal when forming relations. The closest earlier note is [per-class-converse](per-class-converse.md): its cusp union records straight walks, and its equivalence closure records broken walks. D14 refutes transitivity within one off-class. Neither result refutes full lighting transitivity. Even within one physical cusp, specify lifts before treating strands as equivalence classes. Union over compatible lifts or directions can lose transitivity.

Let E be physical lighting and P equality of the canonical quotient-image orbits at the marked pole. The edge involution argument in cert-a extends to a smooth wall mark: its unique doubled point is mirror-fixed, so its image is a singleton mirror orbit. The primitive-step proof covers a transverse wall endpoint. Consequently E⊆P and even the connected-component relation E*⊆P. A relay for an FP-separated pair is impossible. Same-class completeness on this grid would assert E=P. This splits exactly into TR (E=E*) and connectivity (E*=P). For a converse stated only on each pair’s coarsest grid, check normalization before transporting such an equality to a fixed grid. TR alone also says nothing about different-class pairs.

A hypothetical failure consistent with TR is a primitive cell group with a parity fiber containing only two regular physical marks, both dark, with a regular off-class transposition. Then Π is indiscrete by primitivity, but the lighting components in that fiber are singletons. Other fibers can have clique components. This describes a logical possibility, not a constructed billiard room. Even proving connectivity by local two-unit edges needs a geometric theorem across necks. An axial move needs a legal segment throughout its length. Joining two known edges across different states is exactly a single-state realization step for *physically realizable* broken chains, a narrower input than arbitrary sheet monodromy in d61/d219/d220. I have neither a proof of strict inequivalence for actual rooms nor a full-lighting counterexample.

**The triangle test fails as an iff.** In the L-room [0,4]×[0,2] ∪ [0,2]×[0,4], take S=(1,3), X=(1,1), T=(3,1). Both axial legs have length two and the primitive directions have determinant one. The hypotenuse hits the reflex (2,2). Yet aiming at (3,−1) reaches T after a floor reflection at (5/2,0). The triangle has no interior lattice points. That tests one shortcut, while the reflected chord proves full lighting.

**Wall thresholds.** In the supplied five-cell staircase the two named marks are the only regular lattice sites: its four internal cell edges have eight endpoint incidences, six at the three reflexes and two at the wall marks. There are seven convex corners. The singleton partition certifies the pair; its first primitive step would hit a corner. Earlier d60-fh-star-test/README.md, “Extension: smooth wall marks”, records four certified dark R22 pairs including wall endpoints. The d10–d12 R4 wall counterexample H is lit.

For singleton FP every off-class site is a corner, so 3n≤4r+4 by cell incidences. Two wall marks need two disjoint two-cell stars. For r≤2 this forces n=4 and r=2. The only two-reflex tetrominoes are the T and skew shapes: their two smooth sites have different parities. With an interior mark, all four axial neighbors must be reflex. The third cell at the east neighbor and that at the west each force one more reflex at distinct diagonal neighbors. Thus r≥6 in the mixed singleton case.

For a proper certificate, m≥3 because z≥1 and a degree-three point needs three sheets. Therefore z≥2 by m≤⌊4(z+1)/3⌋. Then r≥kz≥4, settling the wall–wall lower bound. For the mixed case below r=6, necessarily k=z=2 and m=3 or 4. Every reflex lies over a degree-three point since the inner degree is two, so r=4. Use the canonical quotient and the degree-two physical symmetry of [d223’s half-room argument](l1-imprimitive-22.md). For an axial symmetry N is the double of the half-room: front and back exchange across the mirror. The half-room has two reflexes and at most four cells. It must be a T or skew tetromino. Its smooth sites have different parities, contradicting FP on N. For a half-turn, the center is interior. If S is an off-center interior mark, its orbit and the wall orbit require 8+4 disjoint cells of the marked parity, exceeding n≤8. If S is the center, its star and the wall orbit require 4+4 cells, so m=4. Both lifts of the center ramify over degree-one points of N above the marked pole. But q=2m−2−2z=2 consumes all four sheets there in transpositions. This excludes the last case.

For sharpness, double the five-cell staircase across its supporting wall y=1. The joined wall’s two convex ends straighten, leaving six reflexes and 16 walls. The mark (1,1) becomes interior and (3,−1) remains on the wall. Folding back onto the staircase gives two-cell blocks, corner-only off-classes downstairs, and distinct marked images. All constructions use the unit coarsest grid. These minima concern FP; the full dark-pair minima without FP would require another argument.

**Follow-up: single reflex releases in R22.** All nine releases light the original interior pair in the modified rule. With no release, the d55 decorated orbit again closes at 2,592 states with the pair dark. For one release, label the three bottom-left sectors of its unique 6π lift. In each horizontalized state, arrival there permits departure on any of those three rightward germs. Keep the direction fixed and stop at every other corner. The modified orbit test reaches the target for each release.

Here are independently replayable witnesses in the d237 cell coordinates, S=(−1,−2) and T=(1,−4). Each triple gives physical initial velocity and primitive step count. Run the second leg backward from T. Both legs first hit a corner at the listed site. Choose the starting copy of the backward leg so its developed velocity opposes the first leg, possible because the two absolute component pairs agree. All sectors at that physical reflex belong to one cone point. Reversing the second leg therefore gives a permitted continuation.

| Released reflex | From S | From T |
|---|---|---|
| (−1,−3) | (2,−1,1) | (−2,1,1) |
| (−1,−1) | (−4,−3,1) | (−4,3,1) |
| (0,−4) | (1,−2,1) | (−1,2,1) |
| (0,−3) | (1,−1,1) | (−1,1,1) |
| (0,−1) | (−5,9,1) | (−5,9,1) |
| (0,0) | (3,2,1) | (−3,2,3) |
| (2,−4) | (3,−4,1) | (−3,−4,1) |
| (2,−3) | (−5,−9,1) | (5,9,1) |
| (3,−3) | (2,−3,3) | (2,3,1) |

Thus all nine are individually necessary with R22’s geometry and convex-corner rule fixed. This supplies nine private witnesses for this blocker set; a universal lower bound on the size of such sets remains open.
