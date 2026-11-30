Advances: T10, orthoconvex mask 8052, first-return access at one of the two ends.

**Claim (unreviewed).** For all three marked placements of the [8052 gate note](orthoconvex-8052.md), one end admits an open interval of first-return slopes. Launch from T toward the left terminal, or from S toward the right terminal. Cross both gates without a horizontal reversal, reflect at the terminal's far vertical wall, then meet a solid wall on the first return to the opening line. All contacts can avoid corners. The proof allows arbitrary positive real gaps and interior marks in the specified placements. It does not impose the final marked endpoint.

Use the [first-return notation](orthoconvex-8052-first-return.md). The middle column has width C and height H. The left terminal has width l and height P>H. The right terminal has width w and extends q below the middle floor. Its far wall has an opening above relative height d, with 0<d<H. T has relative height t in (−q,0) and distance A from the right gate. S has distance B from the left gate. Thus 0<A<w and 0<B<l.

## A failed left approach forces a deep right chamber

The preceding note proves left access if A<C+2l. Assume A≥C+2l. I claim that q≤H also suffices for left access.

Take the source image t and vary λ over 0<E=t+Aλ<2H. In the middle column use the signed entry height F congruent to E+Cλ modulo 2H, with −H<F<H. Before folding into the left column, the first-return ordinate is W=F+2lλ. Failure throughout the window forces W into the closed bands [−H,H]+2Pℤ on every branch. Isolated wall vertices cannot cause an open set of failures, since both the far and return ordinates vary strictly on each branch.

The slope λ₀=(H−t)/(A+C) reaches the seam E+Cλ=H. It lies strictly inside the window because E=(AH+Ct)/(A+C) belongs to (0,H) when −H<t<0 and A>C. A second interior seam would give a complete branch between seams, on which W spans more than 2H. Thus a putative miss has only this one seam.

Let j₋ and j₊ index the bad bands on its two sides. W jumps down by 2H at the seam, so j₊≤j₋. If the index decreases, W minus its band center jumps up by at least 2P−2H. Its continuous increase across both pieces already totals (A+C+2l)·2H/A>2H. It cannot stay in [−H,H]. If the index stays constant, the two limits H+2lλ₀ and −H+2lλ₀ fill the same closed band. Its center must equal 2lλ₀. But 0<2lλ₀<4lH/(A+C)<2P. Neither alternative permits a miss. Consequently left failure forces **A≥C+2l and R=H+q>2H**.

## The two contacts on the right

Use downward height from the middle roof. The right chamber now spans [0,R]. At its far wall, physical heights in (h,R) reflect legally, where h=H−d<H. At the return gate the desired heights are (H,R).

Launch rightward from S. Write v for its downward height. Choose 0<E=v+Bλ<2H. At the right entrance put F≡E+Cλ modulo 2H in (−H,H). Write D=B+C. On each branch, F has derivative D. The developed ordinates at the far wall and on return are

    U=F+wλ,       W=F+2wλ=2U−F.

Some branch has a W interval longer than 4H. Indeed w>A≥C+2l>D. A complete F branch gives W length 2H(D+2w)/D>4H. Without a complete branch, at most two pieces share the launch window. The longer gives W length at least H(D+2w)/B>4H, using w>2B.

On that branch, omit isolated corner contacts for the moment. A failed return has W in I_j=[2Rj−H,2Rj+H]. A failed far contact has |U−2Rk|≤h. Its W interval J_k has length at most 2h(D+2w)/(D+w)<4h. Since W=2U−F and |F|<H, it also lies within H+2h of 4Rk.

The intervals J_k are mutually separated. Each can meet only I_(2k), since H+2h<2R−H. Both assertions use R>2H and h<H. The I_j are mutually separated as well. Each connected portion of the forbidden set therefore spans at most 4H. To see this, a single interval has the claimed bound. For an overlapping I_(2k) and J_k, either one contains the other, or their union has one extreme endpoint from each. In the latter case its span is at most H+(H+2h)<4H, measured about 4Rk.

The chosen W interval spans more than 4H. It must contain an open subinterval outside both forbidden sets. Removing the isolated far-floor or return-floor contacts leaves an open interval. Both physical contacts then lie on straight vertical walls strictly below their respective openings in the original coordinates. This proves the claim.

## Scope

This argument uses both the far contact and the return contact, even when the right chamber opens into a fourth column. It requires no visit to that column. It gives a launch interval from at least one specified mark. The remaining illumination step must put the other mark on a ray before a later visit exits through the opening. No room or direction search was run.
