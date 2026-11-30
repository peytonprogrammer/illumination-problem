# Offset targets at a shrinking doorway

An explicit ray reaches a target two units sideways from an invisible doorway corner for every opening width 0<g<1. In the original 20-wall room, every lower source also reaches every fixed target in the upper chamber's central 2×2 rectangle for all sufficiently small openings. The opening threshold in the second result may depend on both marks.

![Target region and the reflected trajectory at opening width 3/4](doorway-offset.png)

## An invisible target two units sideways

Use the lower box [0,2] × [0,3] and source S=(1,1). The upper chamber has local origin at the doorway corner C. Translate C to (2−g,3). Measured from C, the original upper room has the following horizontal cross sections. Include the shared interiors at row boundaries.

| Height | Horizontal interval |
| --- | --- |
| (−1,0) | (1,2) |
| (0,1) | (0,2) |
| (1,3) | (−1,1) |
| (3,4) | (0,2) |
| (4,5) | (1,2) |

Interchange the two **upper** coordinates before attaching the box. The old mark (0,2) becomes T=(2,0) locally, or (4−g,3) globally. The isometry transfers the [proof that the sealed corner cannot reach this mark](doorway-upper-leg.md). The upper boundary along y=0 extends from x=0 to x=1 on the doorway side. Upper points below y=0 have x≥1. Thus the sole opening still has width g, and both endpoints contribute one reflex corner. The joined room still has 20 walls.

Choose the smallest d>4/g in the two progressions 2+6k and 4+6k, k≥0. Put

    δ=(1+g)/(d+4),     e=4δ,     u=g−e,     s=1−δ.

Here d is the lower vertical travel, e is the entry distance from C, and s is horizontal speed per unit vertical speed. Since 4/g<d≤4/g+4,

    g > e ≥ g(1+g)/(1+2g) > 2g/3.

In the unfolded lower box use initial abscissa X=1 if d≡2 modulo four, and X=−1 otherwise. Both choices fold to S. Start upward for d≡2 modulo six and downward otherwise. At time d the ray approaches the ceiling from below. The identities X+d≡3 modulo four and dδ=1+u give phase 2−u. Thus the ray crosses e to the right of C, moving right and upward.

At any earlier floor or ceiling contact the time equals d−3j>0. Its phase modulo four equals

    2−3j + (3jδ−u).

The parenthesized offset belongs to (0,1), since 3δ>u and 3j<d. Every contact avoids corners. Earlier ceiling visits have even j. For j≡2 modulo four the base phase is zero, more than g from the opening after perturbation. For j≡0 modulo four the offset is at least 12δ−u=4e−g>g. The ray therefore crosses the opening for the first time at d.

In the transposed upper room the developed ray is (e+sτ,τ), 0≤τ≤4. It reflects successively on y=1, x=3, and y=−1. To check the itinerary, undo the coordinate swap. In the original upper rows, the ray starts at (0,e), and its unfolded abscissa at height one is 4(1−e)/(4−e), strictly between zero and one. It enters the central band and reflects at its right wall. At height three the unfolded abscissa is 4(3−e)/(4−e), strictly between two and three. The physical point lies on the solid left portion of that ceiling. Returning from there, the ray reflects at the left wall and reaches (0,2). The only intervening crossing of the transposed line y=0 occurs at x=2+e/2, outside the doorway. This checks both the target and the upper clearance for every 0<g<1.

For any other fixed lower source, the same upper itinerary works for all sufficiently small g. Its developed image is (4,4), and the lower return period at slope one is twelve. The upper verification works throughout 0<e<1 even though the limiting path hits corners. The [lower return proof](doorway-resonant-return.md) only needs the completed upper itinerary at the actual positive e.

For odd N≥3 and g=1/N, stretch the horizontal axis by N. The marks become (N,1) and (4N−1,3), both odd in each coordinate. A horizontal wall has length N, and the exposed lower ceiling has length 2N−1. A vertical wall has length one. The normalized area is 16N.

## The central rectangle in the original room

Restore the original orientation. Write T=(t,Y) in upper coordinates, with −1<t<1 and 1<Y<3. Fix any interior source in the lower box. For every sufficiently small g the source reaches T.

First suppose Y differs from two. From C take an upward ray of horizontal speed 4k+r, where k≥0 is an integer and 0<r<1. After the first band, the ray enters the central band at (r,1), moving right. There it reflects only on vertical walls until height Y. Its unfolded abscissa at that height is congruent to Yr+4kY modulo four. The two target images are t and 2−t modulo four. A strict match gives a legal upper word. It persists for small e by replacing its slope s₀ with s₀−e/Y. This is the usual mirror unfolding of a billiard path. [Masur and Tabachnikov, *Rational billiards and flat structures*](https://doi.org/10.1016/S1874-575X%2802%2980015-7)

For irrational Y the multiples 4kY are dense modulo four. Some translate of the open interval (0,Y) therefore contains a target image. For reduced Y=P/Q the translates start at multiples of 4/Q. If P>4, the intervals overlap and cover the circle. The only remaining heights are 4/3, 3/2, and two. At 4/3 the only uncovered positions are multiples of 4/3. The target images sum to two modulo four, so at least one lies off those positions. At 3/2 the starts are even integers. For t≠0 one of the images reduces to |t| modulo two, inside (0,3/2). For t=0 use the [vertical column construction](doorway-upper-leg.md), valid since Y<6.

At Y=2 and t>0 the direct upper route has slope t/2. At t=0 the column construction applies again. For −1<t<0 take s₀=1+t/4. The ray crosses y=1 at x=s₀, then reflects at x=1. At y=3 its physical abscissa is 2−3s₀, strictly between −1 and zero. It reflects from that ceiling, then from x=−1. At height two on the way down it reaches x=4s₀−4=t. The upper vertical travel is four. Each wall hit and the gate crossing stay clear of every corner at small positive entry offset.

**Why this reversal matters.** Any upward-only upper passage to height two must enter the central band at some abscissa v in (0,1). Write e for its doorway entry offset. If the signed initial slope is s, then e+s=4k+σv for some integer k and sign σ. At height two its abscissa is the fold into [−1,1] of v+σs, congruent to 2v−σe modulo four. This lies, before folding and after removing the period, in (−g,2+g). Its fold is strictly greater than −g. Hence for t≤−g every successful trajectory must reverse vertical motion in the upper chamber. An excursion that leaves and reenters already makes such a reversal. The construction uses exactly one for each fixed t<0 when g is sufficiently small.

All the nonvertical upper routes here have total vertical travel h<6. The lower box has H=3, W=2. If Hs₀/W is rational, its ceiling return period is at least 2H=6. The previous [rational return argument](doorway-resonant-return.md) gives first entry. The next argument handles every irrational ratio.

## Match an irrational limiting slope to the first doorway crossing

Consider a lower W×H rectangle with interior source (x,y) and sole ceiling opening (W−g,W). Fix s₀>0 and h>0. Suppose an upper itinerary from horizontal offset e reaches the target with initial slope s₀−e/h. Require it to stay in the upper chamber and avoid corners for all 0<e<g and all sufficiently small g. A legal fixed upper word with clearance has this property. The sideways example also establishes it directly for a singular limiting word.

If Hs₀/W is irrational, the lower rectangle supplies a matching first crossing for every sufficiently small g. The height h may be any fixed positive number.

**Choose a rational reference slope inside the admissible slope interval.** Approximate α=(H/W)(s₀−g/(2h)) by a reduced p/q with q≤Q and error at most 1/(qQ), where Q=floor(W/(8g)). Partition the unit interval into Q equal parts and compare the Q+1 fractional parts of kα for 0≤k≤Q. This gives the stated bound. As g decreases to zero, q tends to infinity because α tends to an irrational number. With r=Wp/(Hq), put

    b=h(s₀−r),     a=g−b,     R=2qH,     γ=W/q.

For all sufficiently small g, g/3<b<2g/3, γ≥8g, and R>100h. Indeed |b−g/2|≤hW/(HqQ)=o(g).

At reference slope r choose a launch X=±x and ceiling time 0<d₀<R with X+d₀r≡W+θ modulo 2W, where 0≤θ≤γ. Within one period ceiling phases are spaced by 2γ. Taking the complementary launch (−X,R−d₀) negates the phase offset. These are valid launch choices because ceiling times are H±y modulo 2H.

For any selected signed offset η and a ceiling time d in its class, solve the matching equation by taking

    δ=(η+a)/(d+h),     e=b+hδ,     u=g−e,     s=r−δ.

Then X+ds≡W−u modulo 2W, and s=s₀−e/h. It remains to choose d so that 0<e<g and every earlier ceiling visit stays outside the opening.

* If θ≤4g, choose the longer of d₀ and R−d₀ and its corresponding sign η=±θ. Then R/2≤d<R and |δ|<10g/R. Thus 0<e<g. At an earlier ceiling time d−jH the base phase W−jHr differs from W by at least 2γ, since no full period has elapsed. Its correction jHδ−u has magnitude less than 6g because d|δ|≤|η+a|. Every earlier ceiling visit stays more than g from W.
* If θ>4g, keep η=θ. Choose the first d=d₀+kR strictly greater than hθ/a. Then 0<hδ<a, giving 0<e<g. Also d≤hθ/a+R, so Rδ≥Rθ/(3hθ/g+R+h)>2g. The last lower bound follows at θ=4g from R>100h and increases with θ. The correction jHδ−u lies between −g and θ≤γ at any earlier ceiling visit. A nonreturn base phase stays at least γ from W after correction. A return has jH≥R, hence correction greater than g and at most γ≤W.

These estimates exclude the closed opening at all earlier ceiling visits. They also establish positive arrival speed s for small g. Formal rectangle unfolding can still register a floor corner or the far ceiling corner. Such a corner cannot invalidate the construction. If it occurs at time c before d, the folded rectangle path retraces symmetrically about c. If 2c>d, the doorway would already occur at time 2c−d. Equality would put the interior source in the doorway. Thus 2c<d, and the ray revisits the source at time 2c. Start there and discard the excursion. Repeating this step removes every corner while preserving first entry and the upper direction. The trajectory has finitely many contacts at each fixed g.

This proof chooses the reference **inside** the slope interval. Approximating only the endpoint can leave insufficient clearance on one side when the source phase nearly equals the corner phase.

## Checks and scope

The [exact checker](doorway-offset.py) constructs each physical polygon from its cells and traces the prescribed ray to the next wall. It rejects intermediate corner hits and checks the exact target and the sole doorway crossing. It replays eight widths in the sideways family, five midpoint targets or widths, and three other rational heights. Two additional prescribed rational references exercise both matching cases. Those finite checks supplement the irrational-slope argument, which uses the inequalities above.

The proofs await independent review. The central rectangle result is pointwise in the source and target. The sideways result covers every width for the named source and target. The upper chamber's outer bands and the universal 20-wall conjecture remain separate questions.
