# Real parameters in a compactness proof of illumination

**Payoff.** If strict paths cover the real interior of each shape chart and lift across every degeneration, finitely many interior witnesses complete an induction on wall count.

**Closest prior attempt.** The thick–thin note already proves the conditional compact-cover reduction. The outsider report identifies its ineffective interior step. The new test asks whether non-lattice marks introduce a separate obstruction and whether R22 darkness survives a transverse deformation with fixed marks. [Thick–thin note](thick-thin.md) · [Outsider report](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d234-route-exploration/outsider.md)

**Prediction before the hand test.** Per-source finiteness and generic illumination leave isolated pairs possible. The R22 pair persists under joint axis scaling of room and marks. A small independent movement of its central reflex should clear the direct segment with the marks fixed.

**Stopping rule.** A dark real marked room with at most 20 walls defeats full real coverage. If the named-room test and cited results supply neither such a pair nor an exclusion, record the unresolved case. An induction needs an additional argument for thick configurations. No discovery search.

## Result

The test supplies no dark example with at most 20 walls. It does narrow the possible difference between the real and lattice assertions.

For each horizontal strip between consecutive vertex heights, list the widths of its connected components. Let Fₓ be the field generated over ℚ by the ratios of these widths. Define Fᵧ using the heights of the corresponding vertical components. These fields depend only on the walls. Translating or independently rescaling the two axes preserves the fields.

**Specialization lemma.** A real dark pair has arbitrarily close dark marked rooms of the same type with coordinates in a real number field k ⊆ Fₓ ∩ Fᵧ. Coordinates here use a translated origin at the minimum wall levels. If the intersection contains no irrational algebraic number, there are arbitrarily close rational examples. Clearing denominators then gives a dark lattice room with lattice marks and exactly the same wall count.

In particular, commensurable wall coordinates on either axis suffice, with arbitrary real marks and arbitrary gaps on the other axis. The conclusion concerns the existence of nearby dark examples. It does not require that the original marks have rational coordinates. It gives no bound on the common denominator.

## Why specialization retains the two physical marks

1. Unfold the room into its four signed copies. Mark every physical corner lift and every lift of the two interior points. Each corner has one lift. Each endpoint has four. Keep their labels.
2. Take a connected degree-two translation cover branched simply at all those labels. Such a cover exists because their number, W+8, is even. Send each puncture loop to 1 in ℤ/2 and the handle generators to 0. The surface relation holds and the image is onto. Pulling back the differential makes every specified point a zero, including the originally regular convex corners and endpoints. There are no additional branch points. This construction lets Wright's cylinder theorem apply in a stratum with only genuine zeros.
3. The physical pair is lit exactly when some source zero and some target zero on this cover admit a straight segment without interior zeros. For the forward direction, stop the physical path at its first visit to the target. Keep the portion after its last preceding visit to the source. This portion avoids every physical corner and both endpoint sets in its interior. Its unfolded segment lifts across the double cover and extends to its branched endpoints. Conversely, a segment between the indicated zeros projects to a physical path with only smooth reflections.
4. Take the conical orbit closure under orientation-preserving real linear maps of this labeled surface. The absence of all these labeled connections persists throughout the closure. It is invariant under the linear maps. A saddle connection persists on an open set of its stratum, for example by extending it to a triangulation and retaining its edge. Thus absence is closed. The use of labels prevents any exchange of a physical endpoint with a forbidden corner. Locally the finite labeling cover leaves the period equations unchanged on each branch. [Lelièvre, Monteil, and Weiss, section 2.2 and Theorem 4](https://arxiv.org/pdf/1407.2975)
5. Any horizontal cylinder upstairs has a core at a generic height, away from the marks and vertex levels. Downstairs the horizontal billiard segment runs between the two ends of one width w. Its four-copy period is 2w. Its lift closes after one or two periods, so the upstairs circumference is 2w or 4w. The identical argument applies to vertical cylinders. Wright's Theorem 1.9 applied first horizontally and then after a quarter turn gives k ⊆ Fₓ ∩ Fᵧ. Wright's field theorem says k is a number field. Both theorems apply to the same orbit closure. [Cylinder deformations, Theorems 1.8 and 1.9](https://arxiv.org/pdf/1302.4108)
6. Fix the weak orders of all wall and mark coordinates and use their positive gaps as variables. Hold the combinatorial gluing and double cover fixed locally. In an integral relative homology basis, periods are integral linear functions of the gaps and their imaginary multiples. To see this, subdivide the signed copies on the wall-and-mark grid and lift the edges. Relative cycles between zeros can be represented by chains in that grid. Each edge develops to a signed horizontal or vertical gap. The deck involution fixes every zero, so use a period chart with a fixed topological marking. Pull back one local branch of the conical orbit closure in this chart. Its homogeneous period equations over k become linear equations over k in the real gaps. Their kernel contains the original gap vector. A basis from elimination over k gives dense k-valued points in this real kernel. Choose them close enough to preserve positivity, distinct interior marks, simplicity, and the chosen chart. These physical rooms remain on the dark branch from step 4. [Wright, field of definition and period coordinates](https://arxiv.org/pdf/1210.4806)

The earlier generic-line argument applies the cylinder bound to the unmarked room on a prescribed deformation line. The double cover here retains both physical marks, and the intersection uses both axial cylinder decompositions at the given room. This gives the implication from a dark real room to a dark lattice room under the field condition. It does not compute an orbit or use a height cutoff. [Earlier generic-line test](generic-line.md)

## Fixed-room corollary

In a fixed lattice room, every dark real pair is a limit of dark rational pairs in that same room. Consequently, if every distinct interior rational pair is lit, every distinct interior real pair is lit. This recovers d16 Corollary 1. [D16 reduction, section 6](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d16-real-to-rational/reduction.md)

Both width-ratio fields equal ℚ, so step 6 gives a rational linear system. Fix each wall level at its original rational coordinate by fixing the sum of the fine gaps from the origin to that level. These additional rational equations leave the original marked gap vector in the solution set. Gaussian elimination gives a rational particular solution and a rational basis for its translation space. Rational points are therefore dense in this affine slice. Choose them within the same open chart to retain darkness, interiority, and the wall positions. D16 also gives an elementary proof and describes the possible form of an irrational dark pair. [D16 review](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d16-review/review.md) · [D265 review, findings 4 and 5](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d265-review-compactness/review.md)

## An explicit two-sided test on R22

Keep S=(0,0) and T=(2,2) fixed. Move every vertex on the supporting line x=1 to x=1+ε, with |ε|<1/2. This increasing change of x levels preserves the boundary order, strict simplicity, and all 22 walls. The marks stay interior. [R22 boundary cycle and darkness theorem](../../../preprints/twenty-two-wall/manuscript.tex)

- For ε>0, the diagonal y=x crosses height 1 at x=1, strictly left of the displaced reflex at (1+ε,1). Between heights 0 and 1 the traversed row extends from −1 to 1+ε. Between heights 1 and 2 it includes the whole diagonal. The chord reaches T.
- For ε<0, reflect T in the roof y=3 to obtain (2,4). The developed line y=2x crosses height 1 at x=1/2, inside the first row. At height 2 it reaches x=1, strictly right of the upper row's left boundary 1+ε. It hits the roof at (3/2,3), in the interior of the wall. The reflected leg stays in 1+ε<x<3 until it reaches T.
- At ε=0, the direct segment hits (1,1). The reflected candidate hits (1,2). The existing R22 theorem rules out every other path at that parameter.

Thus the fixed pair is dark only at zero on this entire transverse interval. Moving the room and marks together by positive axis scalings preserves darkness because those maps commute with reflections in orthogonal walls. The two statements distinguish dependence on the deformation direction. Neither classifies the other gap directions.

## What the finiteness theorems establish

Orthogonal rooms have rational angles even when their wall gaps are irrational. Lelièvre, Monteil, and Weiss give finitely many dark targets per source in a rational polygon. Their surface theorem allows exceptional pairs to run along a correspondence. It gives no blanket periodicity conclusion. Hubert, Schmoll, and Troubetzkoy’s Theorem 1 gives at most countably many dark targets per source on a prelattice surface. Their Theorem 2 gives finitely many on a Veech surface. These bounds permit a single dark pair. [LMW, Theorem 2 and Corollary 3](https://arxiv.org/pdf/1407.2975) · [HST, Theorems 1 and 2](https://arxiv.org/pdf/math/0602394)

The fixed-room corollary follows from the rational affine slice. It is independent of Wolecki’s whole-polygon finiteness claim, whose orthogonal case d16 discusses. [D16 review](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d16-review/review.md) · [Proof objection, section 6.4](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d16-real-to-rational/reduction.md)

## Compactness decision

A counterexample confined to real parameters would require the two fields to share an irrational algebraic number. For example, separate width and height fields contained in ℚ(√2) and ℚ(√3) cannot support a real-only counterexample. Both axes sharing ℚ(√2) passes this necessary test. The field condition supplies no dark pair there.

Even a proof for every boundary degeneration would leave this thick interior question. The induction also requires lifting witnesses through each type of degeneration. Neither question follows from generic illumination. The next distinguishing case is a single named room with the same quadratic field on both axes. It needs an obstruction or a specialization that forces k=ℚ despite that common field. The 8052 work remains with Astra.
