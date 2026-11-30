Advances: T10, Ferrers staircase.

**Prediction before calculation.** The retained travel term should carry the two-axis comparison past the product threshold. I expect a highly unequal pair of apertures to be the hardest case. Stop the width argument if a named placement defeats it on both usable axes, and distinguish its actual winding rows from the estimate. No parameter search.

## Theorem and scope

Every strictly simple orthogonal lattice room with turn word LLLLLRLRLR lights every pair of distinct interior lattice points, at every size. The independent d261 review found the proof SOUND. [d261 verdict](../d261-review-ferrers/review.md)

The reviewed d169 classification gives one mask, 4991, with 322 placement types. It settles 321 and identifies the remaining pair as the open top cell against the open bottom-right cell. Strictly monotone step coordinates exclude a separate coincident order type. The proof below covers this last placement. [d169, sections 3 and 5](../d169-review-d15r3/review.md)

Write w<u<v<W for the widths from top row to bottom row, and d,e for the two intermediate heights. Let the bottom row have height h. Write S=(x,h+e+d+a) and T=(z,h−b). Set B=w−x, C=u−w, P=v−u and A=z−v. Every gap here is positive. Scale each axis to give B=b=1. An axis scaling preserves straight segments and the velocity sign changes at axis-parallel walls. It suffices to construct a chord in these real coordinates and scale it back.

Use the following variables in scaled units:

    s=e,   c=C,   l=1+s,   m=1+c,   t=d,   f=P,   p=a,   q=A,
    H=t+p, Q=f+q, X=H/l,  Y=Q/m,   T₀=tm/(cl),   F₀=fl/(sm).

Here w>1, x=w−1, u=w+c, v=u+f, z=u+Q. Transposition exchanges (s,l,t,p,X,T₀) and (c,m,f,q,Y,F₀). The transposed first width is h/b>1 because the target depth satisfies b<h in the original units. The reviewed d171 chord criterion handles tf≤sc. Hence assume tf≥sc, so T₀F₀≥1. [d171, section 1](../d171-review-ferrers-res/review.md)

## Gate tests used in the proof

These three tests follow from the [strict Ferrers windows](ferrers-route.md) and their [two-axis derivation](ferrers-aperture-ratios.md).

* The vertical sweep with both intermediate windings zero hits if Y≤min(1/T₀,F₀). Indeed tQ/l≤c and sQ≤lf. The first inequality admits every first crossing in (−w,w) at the middle gate. The second admits every middle crossing in (−u,u) at the last gate. A source image reaches the open first interval because its spacing is 2w(l+t)/(l+H)<2w. The horizontal version uses X≤min(1/F₀,T₀).
* When X,Y<1, the pair is lit. If T₀≤1 or F₀≤1, one of the preceding tests applies. Otherwise T₀,F₀>1. The direct line clears the middle gate because HQ<lm. Its horizontal advance per unit descent is κ=(m+Q)/(l+H). The first gate requires pκ<1, equivalently p(c+Q)<l+t. Indeed p<l/m, Q<m and t>cl/m give p(c+Q)<l(c+m)/m=l+cl/m<l+t. Transposition gives q/κ<1 at the last gate.
* For X≥1, round the last winding to maximize the middle interval length J, and round the middle winding toward that interval's midpoint. With Δ=2u−J, these roundings give

      Δ ≤ (sm(Y−F₀))₊,      Δ ≤ ((w+c)(1−s)−sf)₊.                (1)

  Here h₊ denotes max(h,0). The first bound uses zero last winding as a competitor. For the second, the rounded interval has radius lv and center distance at most v in middle coordinates. One side extends past u and the other extends at least sv. A sufficient condition for a hit is

      Δ ≤ 2w(X−1)/(X+1) + 2ct/(l+t).                             (2)

  In detail, let α=l/(l+t). The first-window length is at least the minimum of 2w, J/α, and w+J/(2α)−u when this minimum is positive. Inequality (2) makes the last term at least 2w(l+t)/(l+H). The term 2w exceeds that value since H>t. For J/α, use X≥1: H≥l and J>u>w imply J(l+t)/l>2w(l+t)/(l+H). The largest actual source-image gap equals 2 max(w−1,1)(l+t)/(l+H), strictly smaller since w>1. Thus equality in (2) gives a legal chord. In particular full J suffices at X≥1. The gate windows exclude reflex endpoints. A zero crossing lies on the common smooth wall. [Unfolding and velocity signs](../d170-review-ferrers2/review.md)

## Exactly one large total

Transpose if needed so X≥1>Y. If s≥1, (1) gives Δ=0. Otherwise s<1. If F₀≥Y, again Δ=0. This leaves 0<F₀<Y<1. If X≤1/F₀, the horizontal zero-winding test applies because T₀≥1/F₀.

Suppose X>1/F₀. In (1), Δ≤sm(1−F₀)≤m(1−F₀). The right side of (2) is at least

    2(1−F₀)/(1+F₀) + 2c²/(mF₀+c).

This uses w>1 and t≥cl/(mF₀). The displayed sum dominates m(1−F₀) for every c>0. To see this, put v₀=1−F₀. Subtracting the first term from m(1−F₀) gives

    v₀(2c−mv₀)/(1+F₀) ≤ c²/[m(1+F₀)] ≤ 2c²/(mF₀+c).

The first inequality follows by completing the square. This proves (2).

## Both totals large

Suppose X,Y≥1. If s≥1 or c≥1, the corresponding sweep has Δ=0. Hence assume 0<s,c<1. The two numbers X−Y+F₀−1 and Y−X+T₀−1 sum to T₀+F₀−2≥0. Choose the orientation with nonnegative margin, taking it as vertical below. The argument allows arbitrary unequal aperture ratios.

Put Z=X−1, A₀=sm and B₀=(w+c)(1−s)−sf. When B₀≤0 the interval is full. Otherwise (1) gives Δ≤min(A₀Z,B₀). The excess of this minimum over the first term in (2) is at most

    max(0, B₀(2A₀+B₀−2w)/(2A₀+B₀)).                            (3)

Indeed A₀Z−2wZ/(2+Z) is convex up to Z=B₀/A₀. Its maximum on that interval occurs at an endpoint. Beyond that switch B₀−2wZ/(2+Z) decreases.

Only a positive surplus U=2A₀+B₀−2w needs payment. Its exact value is

    U = lm−2−sf−l(w−1) ≤ s(2c−f)−l(w−1).

The inequality uses lm−2≤2cs, equivalent to (1−s)(1−c)≥0. Thus U>0 forces f<2c and w<1+2cs/l≤m. Consequently B₀≤2m(1−s), and B₀/(2sm+B₀)≤1−s. Formula (3) is at most s(1−s)(2c−f).

The retained term pays this amount. Since tf≥sc,

    2ct/(l+t) ≥ 2sc²/(lf+sc) ≥ s(1−s)(2c−f).

For the second inequality put z₀=f/c in (0,2). It suffices to prove (1−s)(2−z₀)(lz₀+s)≤2. The quadratic in z₀ has maximum (2l+s)²/(4l) before multiplication by 1−s. Finally

    8l−(1−s)(2l+s)² = 4+3s²+9s³ > 0.

This proves (2) on the selected axis. The small-total, mixed-total and two-large-total cases exhaust the residual placement.

## Verification

One hand-picked switch point gives a positive deficit in the actual rounded middle interval. Take widths (441,756,1001,2100), heights (900,280,210,630) and marks (21,1908), (2002,210). Here B=b=420 before scaling. Rounding the last winding gives a tie, since the unrounded value is 1/2. Take the zero winding. It loses exactly B₀=73/120 in scaled middle coordinates. At X=Y=178/105 the excess over the first term of (2) is 2263/33960. The retained term is 6/13. The source image −2625 and middle winding 1 give the physical gate abscissas 190141/849, 78029/283 and 136836/283. The line reaches the target at 2002. All three crossings are strict.

The [verification script](verify_ferrers_clearance.py) checks eight algebraic implications over the reals by asking Z3 for a violation. It also folds the prescribed chord separately in each physical band. From this directory run:

```sh
/tmp/illum-smt/bin/python verify_ferrers_clearance.py
```

All eight negations return UNSAT. The script checks the eight listed algebraic implications and the named chord. The referee checked bounds (1) and (2), mixed-case monotonicity, and the final chain of inequalities by hand. The referee also checked the rearrangement of (2) and the J/α comparison with Z3. The geometric scope comes from the cited gate proof and d169. No room, parameter or direction search was run.
