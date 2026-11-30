Advances: T10, Ferrers staircase. Two regions with unequal aperture ratios admit a chord at every size.

## Theorem

Let s=e/b and c=C/B in the open top-cell to bottom-right-cell placement of mask 4991. Either of the following conditions suffices for lighting:

1. (1+s)(1+c) ≤ 2.
2. Both s ≥ 1 and c ≥ 1.

A third sufficient condition compares travel distances instead of aperture sizes. It holds at any s and c. The proof below gives that condition and a narrower residual. These claims await independent review.

Use the [Ferrers gate equations](ferrers-route.md) and the [matched-aperture proof](ferrers-unequal-steps.md). Normalize b=B=1 independently on the two axes. Here c denotes the normalized horizontal step C, not the top row height. Let w>1 be the first width, u=w+c, and put

    l=1+s,       m=1+c,       t=d,        f=P,
    p=a,         q=A,         H=t+p,      Q=f+q,
    X=H/l,       Y=Q/m,       T=t/(cl/m), F=f/(sm/l).

Thus z=u+Q and the normalized direct line advances horizontally by (m+Q)/(l+H) per unit of descent. Transposition exchanges (s,l,t,p,X,T) with (c,m,f,q,Y,F). Assume tf≥sc, since d171 already covers tf≤sc. In particular TF≥1. [d171 chord condition](../d171-review-ferrers-res/review.md)

## A sweep with zero intermediate windings

If Y≤min(1/T,F), the vertical sweep hits. Indeed tQ/l≤c and sQ≤lf. The latter is sq≤f. At zero last winding this makes the full middle interval (−u,u) admissible. At zero middle winding the upper constraint on the first coordinate E is E<u−tQ/l. This admits the entire interval (−w,w), since u−tQ/l≥w. Interpolation from E to z>0 ensures the lower constraint. A source image in that open interval always exists because its image spacing is 2w(l+t)/(l+H)<2w. Transposition gives the same conclusion for X≤min(1/F,T).

**Small totals.** If X<1 and Y<1, every placement is lit, for arbitrary s,c. When T≤1, TF≥1 gives F≥1 and the vertical zero-winding test applies. When F≤1 use the transposed test. Otherwise T,F>1, so p<l−cl/m=l/m and q<m−sm/l=m/l. Thus pq<1. The direct line clears the middle gate because HQ<lm. It cannot fail both outer gates: that would require pκ≥1 and q≥κ for its positive horizontal advance κ. If one outer gate fails, repair it by changing the source image in that orientation. Both other crossings decrease and remain above −w. [Outer-gate repair](ferrers-unequal-steps.md)

## A width comparison independent of the middle travel

Suppose X≥1. Write Δ=2u−J for the width lost from the middle-gate interval after rounding the last winding. The zero-winding choice and the nearest-winding bound give, respectively,

    Δ ≤ max(0, smY−lf),       Δ ≤ max(0, u(1−s)−sf).

The first identity inside the maximum is sq−f. For the second, rounding bounds the center offset by v=u+f in middle coordinates. The admissible radius is lv. One side reaches beyond u, and the other reaches at least sv.

At X≥1, full width suffices, including X=1. More generally, a sufficient condition is

    Δ ≤ 2w (X−1)/(X+1) + 2ct/(l+t).                         (1)

To derive (1), start from the first-window term w+J(l+t)/(2l)−u. Require it to exceed or equal 2w(l+t)/(l+H) and substitute J=2u−Δ. The other two terms of the minimum exceed this same comparison value. The actual image gap is strictly smaller since max(w−1,1)<w. [Three-term width estimate](ferrers-two-axis.md)

Suppose lm≤2 and X−Y+F−1≥0. Then 0<s<1 and

    Δ ≤ min(sm(X−1), u(1−s)) ≤ 2w (X−1)/(X+1).

For the second inequality put Z=X−1, A=sm, and B₀=u(1−s). For 0≤Z≤B₀/A it suffices that A(2+Z)≤2w. Above the switch, 2wZ/(2+Z) increases and the left side stays at B₀. Thus 2A+B₀≤2w suffices everywhere. At w=1 this is precisely lm≤2. Increasing w adds 1−s on the left and 2 on the right per unit. This proves (1).

If X,Y≥1, the vertical and horizontal comparison margins sum to T+F−2≥0. If X≥1>Y and the vertical margin fails, then F<1 and X<2−F≤1/F≤T. The horizontal zero-winding test applies. Exchange axes in the remaining order. Together with the small-total result this proves assertion 1.

For assertion 2, s≥1 makes the vertical interval full, and c≥1 does the same horizontally. Any total at least one supplies a sweep. The small-total result covers the other placements.

## Remaining target

After d171 and the matched-aperture result, an unresolved pair must satisfy tf>sc, s≠c, lm>2, and max(X,Y)≥1. Also X≥1 forces s<1, and Y≥1 forces c<1: an available full interval would otherwise light the pair. The width proof drops the positive allowance 2ct/(l+t) in (1). Above lm=2, its simple bound fails at w near one; that leaves the exact allowance and the winding offset available. No room, ray or parameter search was run.
