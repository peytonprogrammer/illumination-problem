Advances: T10, orthoconvex mask 8052, an explicit width threshold for a chord and a lower bound on right-wall visits below it.

**Result (unreviewed).** A sufficiently wide right chamber lights the specified pair on all three 8052 placements. The ray reflects once at its far wall and hits T before returning to the mouth. The solid wall can occupy any positive fraction allowed by this chart. A left-side miss does not force this width threshold. In a shorter family, reaching T on the first rectangular right-terminal excursion can require arbitrarily many far-wall reflections.

## Width threshold

Use the [either-end geometry](orthoconvex-8052-either-end.md). In downward coordinates the middle height is H, the right height is R=H+q, and the right wall opens down to h=H−d. Thus 0<h<H<R. The target has downward height z in (H,R), at horizontal distance A inside the right chamber. Its width is w>A. The source is B units from the first gate and the middle column has width C. Put

    D=B+C,   K=D+A,   M=D+2w−A,
    δ=min{ HC/(2BD), H/(2D), (q+2d)/(2K) }.

If Mδ>8R, one right-wall reflection suffices. In particular w>max{A,(8R/δ−D+A)/2} is an explicit threshold. It uses only real lengths.

**Entrance branch.** Write v for the downward source height. In the slope window 0<E=v+Bλ<2H, the first gate is legal. The right entrance representative is F=v+Dλ−2Hi in (−H,H). Its integer i increases by one at each excluded reflex slope. On each branch let L=F+Aλ and define its lift L*=L+2Ri. It has derivative K and jumps *up* by 2q at each seam.

Trim δ from both ends of the first gate window. Its remaining length is at least H/B+H/D>2H/D. It therefore contains an interior seam. The span of L* across this window exceeds 2H+2q=2R, including jumps. Some residue −z modulo 2R lies strictly between its limiting endpoints. If a jump skips that value, one of the two one-sided limits is within q of it. If no jump skips it, use its preimage. Thus at some slope or one-sided limit, |L+z−2Rj|≤q for an integer j.

Move within that branch for a slope distance δ. At a seam choose the specified side. Inside a branch choose the side with more space until its next seam. Seams are 2H/D apart, and the original gate endpoints have at least δ clearance. On the resulting open interval of length δ the same j works and

    |L+z−2Rj| ≤ q+Kδ < 2(R−h).

The last strict inequality follows from R−h=q+d. The margin exists even for a shallow right chamber.

**Target and far wall.** On this interval write F=f+Dλ. A target image Z=z+2Rn prescribes λ=(Z−f)/M. The far-wall ordinate U obeys 2U=Z+L. Choose n+j odd. Then U is within R−h of an odd multiple of R, so the far contact lies strictly on the solid wall unless it lands exactly on the floor corner. The exceptional corner requires L+z−2Rj=0, which occurs at most once since K>0. Slopes of the chosen parity have spacing 4R/M. The strict width condition puts at least two such slopes in the interval. At least one avoids the corner. Folding gives the target after horizontal travel 2w−A, strictly before the first return. The interior gate conditions and this one wall contact check the complete chord.

## Why the left miss does not give a lower bound on width

The [left-miss proof](orthoconvex-8052-target-return.md) grants every leftward launch reaching the first gate and never uses the right width once w>A. The following variation also excludes any fixed upper bound on the number of far-wall contacts in the reverse rectangular excursion.

Use k≥3, A=6k, R=16kA, P=16k, and **w=9k=3A/2**. Set x=(0,2,3,3+w,3(3+w)). For the calculation measure vertical distances in double units. In these units set y=(0,R−2,R−3/2,R,R−2+P), S=(1,R+10), T=(3+A,R−8A). Double all ordinates and vertical velocities to obtain the orthogonal lattice realization. The middle height remains 2 in the calculation. The additional right opening occupies its upper 3/2 units. Neither modification changes any of the left-side arithmetic. Every direct left entry still misses S before escape. Here δ≤1/2, M=2+2A and R=16kA, so the width theorem does not trigger.

For a direct entry from S on the right, every first gate image has slope λ=λ₀+ε, with λ₀≡±12 modulo 32k and |ε|<2. This follows from source height −10, reflection about height 2, source period 2P and B=1. The signed right entrance F has |F|<2. Consider the first stay in the rectangle, without entering the fourth column or exiting back to the middle. After J far-wall contacts, a visit to T's abscissa has travel u=2wJ±A>0, hence u/A is a positive integer. At this visit the extra multiples of 32k in λ₀ disappear modulo 2R. One representative of the ordinate therefore has magnitude strictly between 10u−2 and 14u+2. The smaller bound already exceeds the target height 8A. To hit ±8A modulo 2R the magnitude must reach at least 2R−8A. Since u≤(3J+1)A, necessarily

    J > (32k−22−2/A)/42.

This is a bound on a specified class of paths. It does not bound the shortest unrestricted billiard path. These rooms also evade the two earlier sufficient tests in the [8052 gate note](orthoconvex-8052.md). In physical units d=1, e=3, x₄=3x₃ gives Q=1, and x₃−2+9<3x₃. The earlier horizontal bound would require A≥2(1+2(R−2)/2), which fails.

**Attainment on an infinite subsequence.** Let k≡4 modulo 9. Choose J=(8k−5)/9 and u=(3J+1)A. Then 12u=2R−8A. Take λ=12+2/(u+2). The first gate has representative 2+2/(u+2), and F=−2+4/(u+2) at the second. At any terminal travel 0≤s<u the ordinate lies strictly between 12s−2 and 12s. At each side contact s is a positive multiple of w, so 12s is a multiple of 18A. It lies between 18A and 2R−8A. After folding, the side contact clears both openings. It also misses the floor corner: 12s and R are multiples of A, whereas the correction lies strictly between −2 and 0. At s=u the correction vanishes and the ray hits T. Thus a rectangular excursion exists and its required far-wall count grows linearly in k on this subsequence.

At k=4, the physical room has grids (0,2,3,39,117) and (0,3068,3069,3072,3196). A prescribed exact wall replay from (1,3092) with velocity (121,−2906) reaches (27,2688). Its vertical-wall contacts have abscissas 39,3,39,3,39,3. No room or direction search was run.

**Rounding for every k≥16.** The same family admits an excursion with O(k) far-wall contacts for all large k, without the residue restriction. On the positive branch 12<λ<14, F=2λ−26. Aim at Z=2R−8A via travel u=A+2wJ. The eligible interval for u is ((Z+26)/14−2,(Z+26)/12−2). Its length is (Z+26)/84>6A=4w for k≥16. Its lower endpoint exceeds A. It contains two consecutive choices of J.

For either choice the developed height increases from F to Z. Its first side contact exceeds 12w−2, and its last stays below Z. Thus folded side contacts clear the openings. The only possible corner occurs when the developed height equals R at a multiple of w. The travel at that floor crossing is (R+26)(u+2)/(Z+26)−2. Between consecutive choices it changes by 2w(R+26)/(Z+26), strictly between w and 2w because 8A<R and Z=2R−8A. Both choices cannot hit a corner. This uses the two-image floor argument of the [terminal collar note](../../../../qclass-closure/bbbb/l1-wide-insertion.md). The eligible upper endpoint bounds J by (Z+26)/(36A), linear in k. Together with the lower bound, this gives order k for the fewest far-wall contacts in this excursion class for every k≥16.

**Open case.** Below the width threshold, the lower bound rules out a uniform cap on right-wall visits for these direct-entry rectangular excursions. The rounding proof handles the displayed shorter family for every k≥16. It does not decide arbitrary narrower rooms or exclude simultaneous failure at both ends.
