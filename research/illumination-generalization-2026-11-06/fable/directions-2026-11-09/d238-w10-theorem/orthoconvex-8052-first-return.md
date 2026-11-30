Advances: T10, orthoconvex mask 8052, first return inside the left terminal column.

**Result.** Let A be the horizontal distance from T to the first gate, C the middle-column width, and l the left-column width. If A<C+2l, an open interval of leftward launch slopes clears the left opening on the first return. For each choice of integral widths with A≥C+2l, some lattice heights defeat every direct leftward approach. “Direct” allows all roof and floor reflections before entry. It requires horizontal motion toward the left column until entry. The test does not prescribe the final mark S.

## The first-return interval

Use the coordinates of the [wall-return note](orthoconvex-8052-wall-return.md). The right, middle, and left height intervals are [−q,H], [0,H], and [0,P], with P>H. The mark T has relative height t<0. The left terminal has a real wall above the opening, at heights (H,P). The prediction is that folding at the terminal roof can prevent clearance even when entry is regular.

Choose a source image V in {t,2H−t}+2(H+q)ℤ. Vary the developed slope λ through the interval 0<E=V+Aλ<2H. Its length is 2H/A. This interval clears the first gate. At the second gate take F equal to E+Cλ modulo 2H in (−H,H). Exclude the seams at odd multiples of H, which are reflex hits.

After entry, the first return to the opening line takes horizontal travel 2l. Its developed height is W=F+2lλ. The physical return clears the opening precisely when its height folded into [0,P] belongs to (H,P), provided the far side contact is regular. The closed bands [−H,H]+2Pℤ contain every return to the opening. Their individual lengths are 2H. The remaining forbidden values at the roof and at the far-wall corners are isolated on each branch. Indeed W and the far-wall ordinate F+lλ both have positive derivative there.

If the slope interval contains a whole branch of F, then W ranges over an interval of length 2H(A+C+2l)/(A+C)>2H. Otherwise at most two branch pieces cover the interval, up to a seam point. One has length at least H/A. On it W ranges over a length at least H(A+C+2l)/A. When A<C+2l, this exceeds 2H. A connected interval that long cannot lie in the closed bands. Removing isolated corner contacts leaves an open interval of legal slopes. This proof applies for every q,P,t and uses the actual terminal roof.

## Sharpness with freely chosen lattice heights

Fix integral widths with A≥C+2l. Take H=2, P=4 and an integer L>2 divisible by 8. Set t=H−AL and H+q=2AL. Then −q<t<0. Use the internal right-wall step at relative height 1 and place S at relative height 3 in the left column. Assume l≥2 and the right column extends beyond T, as required for interior marks.

For every image V, the center λ₀=(H−V)/A is a signed L plus a multiple of 4L. Thus Cλ₀ is zero modulo 2H, and 2lλ₀ is zero modulo 2P. Write λ=λ₀+ε. The entire first-gate window satisfies |ε|<H/A. At ε=0 the second gate hits its reflex corner. On either side its signed height and the return residue are

    F = −sign(ε)H+(A+C)ε,
    W ≡ −sign(ε)H+(A+C+2l)ε   (mod 2P).

Indeed (A+C+2l)|ε|<2H, including when A=C+2l. Hence every regular first return folds below H. No launch or winding choice within this approach clears the opening.

## A named control and the reverse approach

Use x=(0,2,3,10,11), y=(0,192m−2,192m−1,192m,192m+2) for any integer m≥1. Put T=(9,96m) and S=(1,192m+1). Here A=6, C=1, l=2. Even launching right and reflecting on the lower wall at x=10 fails to repair the left entrance. Its effective A is 8. The centers for A=6 and A=8 are multiples of 16m and 12m, respectively. Both satisfy the two phase congruences, and both lengths exceed C+2l.

The other terminal does work on this control. From S go right with physical slope −5/4. In the downward coordinate 192m−y, the heights at x=2 and x=3 are 1/4 and 3/2. At x=10 the height is 41/4, on the lower wall. Back at x=3 it is 19, below the middle opening in physical coordinates. The floor is at downward coordinate 192m. All inequalities are strict, so nearby slopes also work.

Thus the counterexample settles the proposed T-to-left construction, even allowing the named lower-wall detour. Universal access to at least one of the two terminals, with the starting mark chosen accordingly, remains open here. A regular first return alone does not put the specified second mark on the ray. No search or census was run.
