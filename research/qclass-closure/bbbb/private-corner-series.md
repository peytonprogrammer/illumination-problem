Advances: L1, testing whether a dark interior pair can survive every single reflex release.

Two fold certificates for the same pair always share an active reflex corner on the same normalized grid. This rules out one construction of independent blockers. It does not prove that releasing a shared corner lights the pair.

## Overlap of two certificates

Use the doubled room Q, the pillowcase B, and the marked parity a from the [certificate theorem](fp-certificate-theorem.md). Write n for the normalized area. Let Q → N₁ → B and Q → N₂ → B be FP quotients for the same interior pair, with degrees m₁ and m₂ over B. Call an off-class physical reflex **active** in a quotient if its image has local degree three over B.

Let s count physical corners active in both quotients. Then

    s ≥ ⌈1 + n(2/3 − 1/m₁ − 1/m₂)⌉ ≥ 1.

**Proof.** The three covering surfaces Q, N₁, and N₂ are spheres. The latter two have genus zero by Riemann–Hurwitz applied to the map from Q. Over each of the four poles, sample uniformly among the n sheet labels. At its incident site let e denote local degree in Q, and let eᵢ denote the corresponding local degree in Nᵢ. Each eᵢ divides e, and e ≤ 3. On a degree-m sphere cover, the sum over poles of the sheet averages of 1−1/e is 2−2/m. Indeed each cycle of length l contributes l−1 to the unnormalized sum. Sampling upstairs induces the uniform sheet distribution in either quotient.

Define Δ=(1−1/e₁)+(1−1/e₂)−(1−1/e). Its total average, summed over the four poles, equals

    2 − 2/m₁ − 2/m₂ + 2/n.

At a, Δ ≤ 1−1/e ≤ 2/3. Elsewhere both quotient degrees are one or three. If either equals one, Δ ≤ 0. If both equal three, e=3 and Δ=2/3. Such a site is a physical reflex; it occupies three sheet labels and contributes 2/n. The total is therefore at most 2/3+2s/n, which gives the first inequality. Each nontrivial separating quotient has degree at least three. Otherwise all three off-class pole permutations would be identities. The product relation would force the fourth to be the identity as well, contradicting connectedness and separation. This proves the second inequality. The argument allows dependent quotients and repeated certificates.

**Meaning of active.** For a fixed FP quotient, releasing a corner outside its active set preserves the certificate obstruction. Each odd primitive landing still projects to a fixed pole sheet, so the return along the projected arc retraces to its starting marked-class point. A released marked-class corner can change the next departure germ, but not that starting point. Apply the same argument at the next odd landing. This is the retracing proof of FP darkness with one allowed physical release. Shared activity removes this particular argument from both quotients. It supplies no compatible ray through that corner. Three or more certificates could also have pairwise intersections without a common corner.

## A serial staircase with two decisive corners

For each even j≥2 use the staircase tile with cells (i,−i) for 0≤i≤j and (i+1,−i) for 0≤i<j. Attach its reflections across y=1 and x=j+1 to the original tile. The copies meet it along disjoint full supporting sides and do not touch each other. The resulting strictly simple room has area 3(2j+1) and 12j−2 walls. Each tile contributes 2j−1 reflexes. Each glued wall endpoint combines two right angles into one smooth angle. The two seam midpoints S=(1,1) and T=(j+1,1−j) are interior marks.

Folding the copies onto the original tile labels an FP partition. Across each glued edge the labels agree, and all other edge moves fold to the tile's own edge moves. The tile's only regular lattice sites are the two distinct smooth wall points S and T, of the same parity. Thus every off-class quotient cycle has length one or three, and the marked images are disjoint. The pair is dark at every length. The first member is R22 up to symmetry.

Take k=⌊j/4⌋ and C=(k+1,−k). The [staircase first-contact construction](staircase-first-contact.md) gives two primitive legs to C in the original tile. Their unsigned coordinate speeds are (p,p−1), with p=3k for j=4k and p=3k+2 otherwise. The leg from T is direct. The S leg cannot reach the right seam before C: its horizontal travel is p≤j, its starting distance to that seam is j, and C lies strictly left of it. To lift this leg, trace backwards from C in the central copy. Any crossing of the top seam exchanges the central and upper copies. The folded endpoint S lies on the seam, where both copies give the same physical point. Other wall events remain ordinary reflections. Thus the two legs meet at the original C through distinct occupied quadrants. Its one-sided continuation joins them, with no other corner contact. The room symmetry (x,y) ↦ (y+j,x−j) exchanges the marks and gives a second decisive corner, (j−k,k+1−j), distinct for even j.

Two prescribed checks used the [existing exact primitive-step tracer](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d239-lattice-lines/lines.py). The launches from S and T used signs (+,−) and (−,+). At j=6 the two legs reach (2,−1) with arrival signs (−,−) and (−,+). At j=8 they reach (3,−2) with (+,−) and (−,+). The unfolded intermediate legs have no interior grid vertex because p and p−1 are coprime.

**Open question.** Can all directions through every active corner still fail to join a specified dark interior pair? The overlap bound concerns local branching. The staircase argument controls an actual direction but uses that tile's geometry. Neither resolves the question in a general room.
