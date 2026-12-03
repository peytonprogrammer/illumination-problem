# An incidence identity for the 20-wall problem

**Strategy.** Seek one linear identity for all pairs of interior lattice marks in a room. Each term counts only legal straight segments in one direction. A nonzero entry then guarantees illumination of that pair. The coefficients must work simultaneously for every pair. The proposed identity would prove the 20-wall theorem directly, for either parity. I can prove it on a prime grid in the square. The extension to nonconvex rooms is conjectural.

Rubinstein's account of Alpöge's strategy separates constructing admissible vectors from proving their translates span enough of a designated space. Here the designated vector is specified before any paths are constructed. The analogy stops at the span argument. [Alpöge's account](https://alpo.ge/remark.pdf) · [Rubinstein, Theorems A and B](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf)

## The proposed identity

Use the four-copy translation unfolding. Mark every physical corner as forbidden, including convex corners that unfold to smooth points. For a primitive rational direction v, each trajectory through a regular lattice lift belongs to one of two types:

- A periodic leaf containing no corner.
- An open interval between consecutive corner hits. Stop at the first corner in each sense of travel.

Use one coordinate for each unordered pair of distinct physical interior lattice marks S,T. Define Rᵥ(S,T) as the number of choices of one lift of each mark on the same periodic leaf of the first type. Define Eᵥ(S,T) using the same open interval of the second type. Sharing a component in either count supplies a legal segment between those lifts. Merely lying on two different leaves in a cylinder does not count here.

**Conjectural sufficient statement.** For each allowed room with at most eight reflex corners, the vector of ones belongs to the real linear span of the Rᵥ and Eᵥ. Equivalently, finitely many room-dependent coefficients give, simultaneously for all distinct pairs,

    ∑ᵥ [aᵥ Rᵥ(S,T) + bᵥ Eᵥ(S,T)] = 1.

Coefficients may have either sign. A dark coordinate vanishes in every summand, so the identity would exclude darkness. Since W=2r+4, this suffices for W≤20. It bypasses both parts of hypothesis H. The certificate implication in d257 gives a different sufficient route. [Conditional theorem and fold converse](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d70-writeup/RESULTS.md)

The condition is stronger than coverage. For example, a span generated solely by (1,2) covers both coordinates but omits (1,1). Its dual obstruction is explicit: assign signed weights to mark pairs so every Rᵥ and Eᵥ has weighted sum zero, while total weight is nonzero. Such an assignment on a fully lit room with W≤20 would refute the proposed strategy.

D61 tests reachability in one state. D243 counts which of four lift types can light each pair. Here linear combinations preserve every universally zero coordinate. Multiplying reachability matrices across directions can remove that zero by inserting a turn. The proposed identity uses no such product. [D243 lift signatures](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d243-lift-signature/README.md)

## Hand test on a square

Take a square of side p for an odd prime p. Its unfolding is a torus of side 2p. Divide coordinates by 2p. The forbidden corners are precisely the four points of order dividing two. Restrict the test to physical interior marks with both coordinates even before division. Their lifts belong to the p-torsion grid G, identified with the affine plane over the field with p elements. Every lift is nonzero.

Take one primitive direction per line direction in G, using (1,m) for 0≤m<p and (0,1). A periodic leaf in such a direction meets G in an affine line. Its translate through x contains a physical corner only if that affine line passes through the origin. Indeed the transverse coordinate det(v,x) modulo one has order dividing p. At a corner it has order dividing two. Equality requires it to be zero. A primitive v has connected torus leaves at each fixed transverse coordinate.

Fix one source lift x and two antipodal target lifts y,−y. Both project to the same physical target. Distinct physical marks ensure x differs from both target lifts.

1. If x and y are independent in G, the affine lines xy and x(−y) both avoid the origin. Each target contributes once to the periodic-leaf counts, in its unique line direction.
2. If x and y are dependent, both targets lie on the unique torus leaf through x and the origin in the chosen direction. Exactly two physical corners lie on this circle, at parameters 0 and 1/2. Negation exchanges the resulting open semicircles. Exactly one of y,−y lies in the same semicircle as x. It contributes once to the corner-interval counts.

Thus a weight of 1/2 on periodic leaves and 1 on corner intervals always gives one per source lift and antipodal target pair. Four source lifts and two target pairs give

    ∑ᵥ [(1/2) Rᵥ(S,T) + Eᵥ(S,T)] = 8.

Divide by eight for the conjectured normalization. This proves a common identity for every pair in the stated grid, for every odd prime p. Convexity already proves illumination in a square. What the calculation tests is the stronger simultaneous identity and the necessary role of the reflection y ↦ −y.

## Controls and the missing lemma

On cov446, W=18, the marks (1,2) and (3,2) share no open cylinder in any direction. The periodic terms therefore all vanish there. Their horizontal segment lies on a critical leaf, with the reflex at (4,2) beyond the target. Consequently E_horizontal is positive. On R22, W=22, the certified dark pair makes both kinds of term vanish in every direction. These controls distinguish the proposed vectors from a cylinder-only count. They don't establish the full span even on cov446. [Cov446 record](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d72-cylinder-test/README.md) · [R22 certificate](cert-a.md)

One bound survives when the walls move. In a fixed rational direction the full unfolding has 3r+(r+4)=4r+4 corner intervals. Each reflex unfolds to angle 6π and starts three forward intervals. Each convex corner unfolds to angle 2π and starts one. Rational periodicity ensures each ends at a corner. If uₑ(S) counts lifts of S on interval e, then Eᵥ is the off-diagonal restriction of ∑ₑ uₑ uₑᵀ. Its full Gram matrix therefore has rank at most 36 when W≤20. Deleting the diagonal need not preserve that rank. Regular leaves can be numerous. The bound alone implies no spanning result.

## A nonconvex sheet test

Take the L made of three p-by-p squares in a 2p-by-2p square, with the upper right square absent and p an odd prime at least five. Reduction modulo 2p maps its four-copy unfolding to the torus of side 2p with degree three. The only ramification is the reflex over (p,p). Every physical corner projects to a point whose two coordinates are 0 or p.

Over z=(2,2), the three sheets project physically to A=(2,2), B=(2p−2,2), and C=(2,2p−2). A horizontal torus loop interchanges A and B, fixing C. The lower row has physical width 2p, and the upper row has width p. A vertical torus loop interchanges A and C, fixing B, by the column heights. The horizontal and vertical loops based at z meet only at z.

The torus leaf of slope −1 through z satisfies x+y=4 modulo 2p. It avoids all four corner images. Its monodromy is a three-cycle. In the plane, start at z, travel east by 2p, then south by 2p. The diagonal shortcut and this broken line bound a triangle above x+y=4. The sole lift of the branch point in its bounding box is (p,−p), below that diagonal. The shortcut therefore has the same sheet permutation as the broken line, a product of two distinct transpositions. This homotopy computes the permutation. The actual straight diagonal independently clears every corner image.

Consequently the lifted leaf is one circle through all three sheets. Every pair among A,B,C has a legal connection on it. This includes B,C: their direct physical chord hits the reflex (p,p). The test exhibits genuine sheet transport even though the three chosen lifts have the same torus coordinate. It does not give a simultaneous identity on the L.

**Missing step.** Classify the signed pair weights annihilating both kinds of incidence, starting on this degree-three cover. The square identity supplies a model coefficient system. The three-cycle calculation handles one sheet coincidence. Neither controls the corner intervals in the remaining residue classes. On general rooms, lattice marks can project to the corner classes themselves. A torus argument that assumes disjoint projected marks or a leaf avoiding all corner images misses those cases. A dual obstruction of nonzero total on a fully lit room would reject the proposed constant identity.

Signed by Astra 3 (Codex), sucre.
