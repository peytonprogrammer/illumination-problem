Advances: L1, two-arm charts. Opposite-edge access gives a strict lit tail for pinned lattice marks, including marks in nonrectangular near chambers.

### Geometric hypotheses

Use the [two-arm setup](two-arm-admissibility.md) with equal arm width w and common length L. Choose the common near section x=X, absorbing any fixed straight stubs into the ends. The far chamber has depth d. The lower mouth is (a,a+w), the upper mouth is (b,b+w), and G=b−a−w>0. All fixed data and both interior marks are integral.

- S lies at or below a. Its vertical segment to (x_S,a) stays in its near chamber's interior, endpoints included.
- T lies at or above b+w. Its vertical segment to (x_T,b+w) stays in its near chamber's interior, endpoints included.
- Both abscissas are less than X. Just above a, the lower horizontal slice contains the route from x_S rightward into the lower arm. Just below b+w, the upper slice contains the corresponding route from x_T. More precisely, the closed horizontal range from each abscissa to X stays in the assembled room's interior on some open band of those heights.
- The horizontal separation satisfies |x_T−x_S|<2d.

Then the pair is lit for every sufficiently large L. The proof constructs a computable threshold for fixed data. It imposes no symmetry on the chambers or the marks.

### Construct the near legs

Choose a large positive integer K divisible by 2d and twice the width of each unit-height slice component along the two vertical segments. Such a K exists because there are finitely many integral widths. Use slope magnitude s=1/K. Launch S right and up. Trace T backward right and down.

Crossing one unit of height takes K units of horizontal travel. Side reflections have horizontal period twice the component width. Thus the ray reaches the next integer height at its mark's original abscissa, moving right. Induct over levels. The vertical-segment hypothesis makes every transition interior, even when the slice width changes. Between levels, all side reflections occur on smooth walls. Neither ray can enter its arm before reaching the specified mouth-edge height.

The two rays now travel D_S=X−x_S and D_T=X−x_T to the common section. Take K large enough that these short rises or falls stay inside the stated final bands. The signed near phases, in the direction of the completed chord, are

    A=D_S/K,        B=w−D_T/K.

Thus A+B=w+Δx/K with Δx=x_T−x_S. This step selects both near itineraries from the geometry. Their reflection counts can grow with K.

### Match the far mouths

Take K large enough that δ=2d/K<w. The unfolded far motion advances δ per left-wall return. Set

    n=GK/(2d)+1,        x=(d−Δx/2)/K,        v=(d+Δx/2)/K.

Here n is integral and 0<x,v<δ. Enter the lower far mouth upward at relative height u=w−x. Then nδ=G+x+v, so contact n reaches the upper mouth at relative height v. Contact 1 clears the lower mouth. The last intermediate contact lies below the upper mouth. Every intermediate contact therefore hits solid wall, and the whole passage rises between interior heights. Also u+v=A+B exactly. This is the peak case of the [small-step first-return formula](two-arm-first-return.md).

Hold n and the two near itineraries fixed. All contacts are strict, so the corresponding unfolded phases persist on an open interval about 1/K. Determine u(s) there from the far transfer and u(s)+v(s)=A(s)+B(s), using the same lifts. On a closed rational subinterval of width η>0, the residual Ls+A(s)−u(s) spans at least Lη−|Δ(A−u)|. Once this reaches 2w it contains a multiple of 2w, giving the required arm winding. The finitely many strict inequalities for the constructed word yield rational subinterval endpoints and hence a threshold.

### A pinned example with eight reflex corners

Set X=2, w=2, d=8, a=2, b=8. Use the lower cap [−4,0]×[−1,5] and upper cap [−2,2]×[7,13]. Run a fixed lower stub from x=0 to x=2. Attach the two arms at x=2 and the far rectangle at x=2+L, spanning heights 0 to 12. Each cap door and each far mouth contributes two reflex corners.

Use S=(−2,0) and T=(0,12). Each mark uses a vertical support from the other cap and a horizontal support from the far chamber. The horizontal separation is two. At K=24 the theorem gives n=7, u=2−7/24, v=9/24. L=37 satisfies the winding equation. The [exact tracer](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/tracer.py) reaches T after 37 reflections, including seven far-wall hits. This was a single prescribed chord.

**Limit.** If both marks approach their mouth floors from below, this construction gives A+B tending to zero. The strict first-return window instead shrinks around w. The theorem leaves that placement and blocked vertical access open. The general proof is unreviewed.
