# A target that moves with the doorway

In the original 20-wall example, fix the lower source at (1,1). For every opening 0<g<1/128, every upper target (−λg,2) with 1≤λ≤2 receives light. Upper coordinates start at the translated doorway corner. These targets require a vertical reversal upstairs by the [midpoint obstruction](doorway-offset.md).

**Choice of test.** The fixed-target theorem allows its threshold to vary with the target. To test uniformity, move the target toward the exceptional midpoint as the opening closes. The reflected upper route predicts that entering sufficiently close to the left endpoint clears the corner.

Choose d≡2 modulo twelve so that δ=[1+(1+λ)g]/(d+4) satisfies

    (λ+1/8)g/4 < δ < (λ+1/4)g/4.

The open interval of admissible d+4 has length

    [1+(1+λ)g] / [2g(λ+1/8)(λ+1/4)] > 12.

The last inequality uses λ≤2 and g<1/128. The interval therefore contains a positive integer congruent to six modulo twelve. Set e=4δ−λg and u=g−e. Then g/8<e<g/4. Launch right and upward with horizontal speed 1−δ and vertical speed one.

At time d the ray approaches the ceiling. Since dδ=1+u, its unfolded abscissa is 2−u modulo four. At any earlier horizontal wall visit d−3j>0 the phase is 2−3j+(3jδ−u). The offset lies strictly between −g and one. When j is odd the base phase is odd, so the ray avoids corners. When j is even the offset is positive because 6δ>u. At a ceiling visit with j≡2 modulo four the folded abscissa is less than one. At every earlier full return, j≥4 and 12δ−u>g. Thus d gives the first entry.

Upstairs the developed abscissa after vertical travel v is e+v(1−δ). At v=1 it lies strictly between zero and one since 3e<λg. At v=3 it lies strictly between two and three. Therefore the ray enters the central band, reflects at the right wall, and returns downward from its ceiling. It reflects at the left wall before v=4, where the abscissa folds from 4−λg to −λg. These contacts stay clear of corners.

This hand calculation gives one threshold across the stated moving target interval. It still fixes the lower source and the target height. The [one-cut reduction](dent-cut-transfer.md) needs both the physical crossing position and the velocity to agree between more general pieces. The proofs await independent review.

The existing physical-wall tracer replayed λ=1, 3/2, and 2 at widths 1/129 and 1/255. All six trajectories crossed the doorway once and made the three specified upper reflections.
