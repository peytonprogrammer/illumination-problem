Advances: T10, Ferrers staircase.

**Prediction before the test.** I give the two width comparisons and the direct chord a 45% chance of covering the matched-aperture slice. A simultaneous failure with strict margins stops that sufficiency claim. I will check the actual winding rows before interpreting a comparison failure. No parameter or ray search.

## Theorem

The open top-cell to bottom-right-cell pair in a Ferrers staircase is lit whenever **C/B = e/b**. The step sizes d and P and the launch distances a and A are free. This is a placement theorem at every size. The marked placement can satisfy the ratio without any symmetry of the room.

Use the notation and strict gate windows from the [Ferrers frame](ferrers-route.md). Independent axis scaling preserves specular reflection at horizontal and vertical walls. Normalize B = b = 1, and set

    s = C = e,    t = d,    f = P,    p = a,    q = A,
    l = 1+s,      H = t+p,  Q = f+q,  L_t = l+t,  D = l+H.

In this frame w>1, x=w−1, u=w+s, v=u+f and z=u+Q. Transposition exchanges (t,p,H) with (f,q,Q) and replaces the first width w by h>1. If tf ≤ s², the reviewed d171 chord theorem suffices. Assume tf ≥ s² below. [d171 chord condition](../d171-review-ferrers-res/review.md)

### When both totals are small

Suppose H<l and Q<l. The direct line moves horizontally by κ=(l+Q)/(l+H) per unit of descent. It clears the middle corner strictly because HQ<l². Indeed the middle crossing is at x+Hκ, and u−x=l.

The first and last corners can both obstruct that line only if pκ≥1 and q≥κ, hence pq≥1. But HQ≥(√pq+√tf)² would then give HQ≥l². At least one outer corner clears.

If the first gate alone obstructs the direct line, keep the target and both intermediate windings zero. Choose a source image whose first crossing E lies in (−w,w). Such an image exists because the period in E is 2wL_t/D<2w. The direct crossing was at least w. Decreasing it lowers both later crossings, since each interpolates between E and z. They stay above −w and below their open upper limits. If only the last gate obstructs, transpose. A direct line crosses strictly inside a staircase corner on one sweep exactly when it crosses on the interior side on the other. This proves lighting, including equality at an obstructing outer corner.

### The width comparison for one sweep

Let J be the middle-gate interval length after rounding the last winding. Put Δ=2u−J. The unshifted last winding loses at most (sq−f)₊ from the upper end and nothing from the lower end. Rounding maximizes interval overlap. Its center error has magnitude at most v in middle-gate coordinates. The third gate has radius lv there. Thus one side reaches at least sv and the other reaches past u. Together these give

    0 ≤ Δ ≤ max(0, min(sQ−lf, u(1−s)−sf)).                  (1)

For H≥l, full width Δ=0 suffices. Indeed D≥2l, and w+ut/l ≥ wL_t/l ≥ 2wL_t/D. More generally the following criterion suffices:

    J − 2ls/L_t ≥ 4wl/D.                                      (2)

To check it, multiply by L_t/(2l). It gives w+J L_t/(2l)−u ≥ 2wL_t/D. The other two terms of the first-window bound, 2w and J L_t/l, exceed 2wL_t/D. The largest signed source-image gap is strictly smaller than this comparison value because max(w−1,1)<w. Equality in (2) is safe. [First-window bounds](ferrers-two-axis.md)

If s≥1, (1) makes the interval full on both axes. Any total at least l therefore finishes the proof. The preceding small-total argument handles the rest. For the remaining sections assume 0<s<1.

For a sweep with H≥l, use the balanced comparison t=f=s and p=q=H−s. This choice preserves H, D, w and u. Define

    Δ* = min(s(H−l), u(1−s)),    L* = l+s.

The proportional-gap proof establishes (2) at J=2u−Δ* and L_t=L*. Specifically, its lower bound J₀ is 2u−s(H−l) up to the switch and u(1+s) thereafter. Its concavity and positive-coefficient calculation bound the third first-window term itself. This uses the t=s calculation, independently of d171. [Balanced width proof](ferrers-signed-rows.md)

Define the signed correction and the clearance margin

    K_t = 2ls(1/L* − 1/L_t),
    M_t = s(H−Q) + l(f−s) + K_t.

**Comparison lemma.** If H≥l and M_t≥0, the vertical sweep hits. When Δ=0 the full-width result applies. Otherwise, both arguments of the minimum in (1) are positive. The first satisfies sQ−lf ≤ s(H−l)+K_t by the margin condition. The second satisfies u(1−s)−sf ≤ u(1−s)+K_t. For this last inequality only t<s needs checking. Put x₀=t/s, so f≥s/x₀. Then

    (−K_t)/(sf) ≤ 2l x₀(1−x₀)/((l+t)(l+s)) < 1.

It follows that Δ≤Δ*+K_t. Substitute this in (2) and use K_t+2ls/L_t=2ls/L*. The balanced comparison proves the lemma.

### Choose the sweep

If H,Q≥l, both comparisons are available. Their margins sum to l(t+f−2s)+K_t+K_f. The first term is nonnegative by tf≥s². For the second, the numerator of 2/(l+s)−1/(l+t)−1/(l+f), over its positive common denominator, equals

    (l−s)(t+f−2s) + 2(tf−s²).

Thus at least one margin is nonnegative. This proves lighting even if neither step equals s.

If exactly one total reaches l, orient the sweep so H≥l>Q. When f≥s and t≥s, M_t is positive. When f≥s and t<s, tf≥s² gives f−s≥s(s−t)/t. Consequently

    (−K_t)/(l(f−s)) ≤ 2t/((l+t)(l+s)) < 1.

Again M_t is positive. This leaves f<s, hence t>s and K_t>0. If M_t≥0, use the comparison lemma. Otherwise set x₀=f/s<1. The failed comparison implies

    H < Q+l(1−x₀) < l(2−x₀) ≤ l/x₀.

Use the transposed sweep with both intermediate windings zero. Its first two widths are w'=h and u'=h+s. Its target abscissa is u'+H. The two inequalities

    fH/l ≤ s,       sH ≤ lt

follow from H≤l/x₀ and tf≥s². Choose any source image with its first crossing E in (−w',w'). The second crossing interpolates between E and u'+H. Its upper gate condition reads E<u'−fH/l, which follows from E<w'. Its lower condition follows by interpolation. The last gate at zero winding admits the whole middle interval by sH−lt≤0, the unshifted bound used in (1) after transposition. This finishes the proof.

### Exact control

Take widths (300,350,470,700), heights (300,25,50,300), and marks (100,598) and (604,100). Here b=B=200. After normalization the totals are 31/25 and 127/100, with l=5/4. Their product exceeds l² by 123/10000. The larger-total comparison margin is −6209/88800, so the last branch matters. In original units the source image −100 and zero intermediate windings give gate abscissas 53596/249, 62396/249 and 79996/249. All are strictly inside the respective gates, and the line reaches 604 at the target level. This is one prescribed chord, with no room or direction scan.

**Remaining target.** Within the residual placement, dP>eC and C/B≠e/b. The proof uses the common ratio in two places: the small-total product inequality and the balanced comparison shared by both sweeps. The result here awaits independent review.
