**Prediction before calculation.** I expect the 6623 single-floor construction to fail on 5964 because its two terminal mouths face perpendicular directions.

# Floor returns on mask 5964

**Decision, 2026-12-01.** The named pair is lit by a single floor reflection. The same construction works for every m in the recorded one-pass obstruction. My prediction missed a possible joining wall: both arms can start on the floor of the target chamber. The common floor spanning both terminals in 6623 is sufficient, but 5964 does not need it. [6623 construction](mask6623-floor-return.md) · [5964 family and residual ranks](staircase-band-certificate.md)

A universal single-return extension fails already at the same doubled ranks, (1,6) to (6,1). A second strictly simple lattice room forces at least two reversals of each velocity component on any connecting path. Its lighting status remains open.

## Named path

Use levels (0,4,8,9,17) on both axes. Launch from S=(3,9) with velocity (16,−3). The ray crosses both passage gates at x=25/3, first at y=8 and then at y=4. It reflects at (11,0) and reaches T=(9,3). Equivalently, the two upward velocities from that smooth floor point are (−16,3) toward S and (16,3) toward T.

The d212 exact tracer confirms these events and the endpoint after four primitive steps. The earlier crossing of y=3 is at x=13 on the way down. The replay uses just the prescribed ray. [Tracer](../d212-review-descent-skeleton/checks.py)

## Formula for every member of the blocker family

Put B=4m, A=2B+1. The levels on both axes are (0,B,2B,A,2A−1). The marks are S=(B−1,A) and T=(A,B−1). Use x−2B as the transverse coordinate and launch rightward and downward with horizontal travel per unit descent

    λ = B+1 + 4/(3B).

During the first unit of descent the ray goes straight to y=2B. It enters the width-one strip at transverse coordinate 4/(3B), strictly between zero and one. After another B units of descent, the developed transverse coordinate at y=B is

    B(B+1) + 4(B+1)/(3B).

Subtract the even strip period B(B+1)+2. The signed remainder r = −2/3 + 4/(3B) lies strictly between −1 and 0. Both the narrow strip and the bottom chamber fold this neighborhood by absolute value about x=2B. The crossing preserves position and transverse velocity.

The bottom chamber has width A. At the floor, its developed transverse coordinate is

    r+Bλ = B(B+1) + 2/3 + 4/(3B).

For B=4 this equals 21, away from the wall images in 9ℤ. For B≥8 the fractional part lies strictly between zero and one. The floor contact is therefore smooth. Reflect vertically there and continue to y=B−1. The total vertical travel after entering the bottom chamber is 2B−1, giving

    r+(2B−1)λ = BA+1 ≡ 1 (mod 2A).

The fold ends at x=2B+1=A. Every side reflection between gates occurs inside a rectangular strip. This joins the specified lattice marks for all positive integers m.

## A sufficient phase-matching hypothesis

In a general 5964 chart write its support levels as x₀=y₀=0, x₁<⋯<x₄ and y₁<⋯<y₄. The following test handles an upper mark in y₂<y_S≤y₃ from which descent starts inside the row [0,x₃]. The lower mark lies in the open bottom row. Put

    w=x₃−x₂, V=x₄−x₂, a=y_S−y₂, L=y_S−y₁,
    t=y₁+y_T, D=L+t.

Choose a source image u=±x_S+2kx₃−x₂ and a bottom image v=±(x_T−x₂)+2nV. The return replaces the direct terminal travel y₁−y_T by t. Set λ₀=v/t and round j to the nearest integer to (u+Lλ₀)/(2w). Take

    λ=(v+2jw−u)/D,      r=u+Lλ−2jw=v−tλ.

Then |λ−λ₀|≤w/D and |r|≤tw/D<w. The latter clears the second gate. For these chosen images and winding, the remaining tests for this itinerary are

    0 < u+aλ < 2w,       r+y₁λ ∉ Vℤ.

The first is the open common-fold window about the right wall x₃. The second excludes both bottom corners. A sufficient test before rounding is |u+aλ₀−w|+aw/D<w for the first window. The sign and period choices allow either transverse launch direction. The terminal identity r+tλ=v gives the actual target upon folding. In the family above, u=−B−1 and v=BA+1 give exactly the displayed slope after rounding.

## Counterexample to a universal single return

Retain mask 5964 and the same ranks (1,6) and (6,1). Take support levels (0,2,8,9,17) on both axes, S=(1,9), T=(9,1). The rows from bottom to top have x-spans [8,17], [8,9], [0,9], [0,2]. Their positive overlaps give the same strictly simple word. The first mouth still has width one, and the terminal fold still has period 18.

Suppose first that y decreases from S with no turn, or decreases to one floor reflection and then increases to T. A minimum must occur below y_T=1, so the only possible reflecting floor is y=0. During the first unit of descent the ray moves in the width-nine row from x=1 to the gate [8,9]. Writing λ=|dx/dy|, even closed gates require

    dist(λ, 9+18ℤ) ≤ 2.

At the bottom gate y=2 the ray must also enter [8,9], the leftmost unit of the width-nine bottom chamber. Trace backward from T, whose local abscissa is 1. The vertical travel to this gate is t=1 directly or t=3 via the floor. All side windings are included in the necessary condition

    dist(tλ, 18ℤ) ≤ 2.

Both t values are odd. The first gate therefore puts tλ within 2t of 9 modulo 18. The terminal gate puts it within two of zero. The centers are nine apart, and 2t+2≤8. Both itineraries fail, even with corner contacts allowed.

A single roof reflection also fails. A strict maximum must lie above S, so the only possible roof is y=17. On descent from that roof the ray leaves the upper chamber at y=9 with x in [0,2]. The last unit to T requires dist(λ,18ℤ)≤2 by the direct bottom-gate condition. During the unit from y=9 to y=8, the width-nine fold therefore ends within four of the left wall. It cannot enter [8,9]. Transposition preserves this room and exchanges the marks. Reversal of the path gives the identical exclusion for x.

Thus even allowing arbitrary transverse reflections, **every path with at most one longitudinal reversal misses**, whichever axis is longitudinal. The two-ray floor return succeeds on the original family but cannot cover every reversal-requiring placement, even within this single rank pair. The missing hypothesis is simultaneous terminal-phase compatibility after choosing the return wall, followed by strict gate and wall-contact clearance. Equal terminal widths and a thin connecting passage do not imply that compatibility. This refutes the unrestricted one-return extension and leaves paths with more returns open.
