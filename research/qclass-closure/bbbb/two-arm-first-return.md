Advances: L1, two-arm charts. At a fixed slope, at most 16 open phase intervals describe all strict first returns through an empty rectangular far chamber.

### The first-return partition

Let H and d be the chamber height and depth. Two mouths of width w occupy disjoint intervals on its left wall. Unfold vertical motion on the circle of circumference Q=2H. For slope magnitude s>0 the phase at successive left-wall contacts advances by the rotation R(z)=z+2ds modulo Q. A mouth at height interval (h,h+w) corresponds to two signed intervals, (h,h+w) and (−h−w,−h). Let E be the union of the four open intervals, retaining their labels. A strict passage enters and exits through mouth interiors and misses every chamber corner. The first later visit to E ends the passage.

Use the following cuts on E.

- For each of the at most eight mouth endpoints p, trace backward to the first R^(−j)p in E with j≥1. Cut there if it exists.
- Do the same for the two near-wall corner phases 0 and H, starting with j≥1.
- An opposite-wall corner occurs half a rotation step after a near-wall phase of −ds or H−ds. For each of those two phases trace backward starting with j≥0. Here j=0 matters if the first opposite-wall contact hits a corner.

Each obstacle cuts at most one starting phase. Any earlier point on its backward orbit already encounters a mouth before that obstacle, or at the intervening starting point. Duplicate cuts only reduce the count. Four starting intervals and at most twelve cuts give at most sixteen open intervals.

Every initial phase returns to E under the unimpeded rotation. For rational rotation its period suffices. For irrational rotation every forward orbit meets an open mouth. Away from the listed cuts the finite itinerary to the first return varies locally constantly. A first change would put a mouth endpoint or a corner on that itinerary. Thus every interval has one return time, destination label, and translation. Cutting smooth mouth endpoints can omit individual legal endpoint paths. The claim concerns strict passages.

For irrational rotation, at least one interval goes from the lower mouth to the upper one. Start in the lower mouth outside the countable orbits of the obstacles. Its orbit eventually enters the upper mouth. The last mouth before that first upper visit is lower. All intervening events are strict, so this transition persists on an interval.

### Which endpoint phases work

Consider a lower-to-upper branch. Write its starting interval J in signed arm coordinates u. On the entire interval the required signed exit coordinate is v=u+c, with a fixed translation c determined by the two labels and return time. The [arm equations](two-arm-admissibility.md) require u+v ≡ A(s)+B(s) modulo 2w. Thus this branch accepts exactly

    A(s)+B(s) ∈ 2J+c   (mod 2w)

before imposing arm winding. Take the union over the lower-to-upper branches. Positive length of this union at irrational slopes gives admissible offsets. The specified pair still supplies its own offset.

If that offset belongs to an open image interval and both near legs are regular, a single branch works for every sufficiently large common arm length L. Indeed, fix the integer lifts in the sum equation and use u(s)=(A(s)+B(s)−c(s))/2 locally. All finitely many strict passage conditions persist. On a closed subinterval of positive width, Ls+A(s)−u(s) spans a full period 2w for sufficiently large L. This applies the earlier winding argument to the actual first return.

### Exact offset window near an integer rotation

There is a closed formula near the zero rotation, including at high slopes. Let δ be the representative of 2ds modulo 2H in (0,w), and let G=b−a−w>0 be the solid gap between mouths. For any regular near legs the strict first-return offset test is exactly

    dist(A+B−w, 2wℤ) < δ [1 − dist(G/δ, ℤ)].

In particular, every offset within δ/2 of w passes strictly if its distance is less than δ/2. Every offset at distance at least δ fails. The integer number of far-wall contacts has disappeared from the formula.

To prove it, follow the four open mouth intervals around the unfolded circle. Their order is lower positive, upper positive, upper negative, lower negative. A step of size δ<w cannot skip a whole open interval. From the lower negative interval the next distinct interval is lower positive, which already ends the passage. A successful first return therefore goes from lower positive to upper positive.

Write the entry height as a+w−x and the exit height as b+v. A strict first return after n contacts requires

    0<x<δ,    0<v<δ,    x+v=nδ−G.

Conversely these conditions suffice. When n≥2, the first intermediate contact clears the lower mouth and the last stays below the upper mouth. Monotonicity puts all the others between them. For n=1 there is no intermediate contact. All opposite-wall phases equal the midpoint of successive near-wall phases modulo H, even if the actual displacement includes full vertical periods. Those midpoints lie strictly between 0 and H.

The offset is w+v−x modulo 2w. For fixed r=nδ−G in (0,2δ), the possible values of v−x fill the open interval of radius min(r,2δ−r) around zero. The intervals for different n have the same center. The largest radius comes from the integer n nearest to G/δ+1, giving the stated formula. This also handles integral and half-integral G/δ. For instance, at G/δ=k+1/2 both choices give radius δ/2. At G/δ=k the choice n=k+1 gives radius δ.

**A sharp test at the limiting slope.** Let 2ds*=0 modulo 2H. Assume both near itineraries stay fixed and regular on a right neighborhood of s*. Write A*,B* for their one-sided limits and D_S,D_T for their horizontal travels. Strict first-return matches occur arbitrarily close to s* on that side exactly when

    A*+B* ≡ w (mod 2w),    |D_S−D_T| < 2d.

Indeed A+B=A*+B*+(D_S−D_T)(s−s*) locally modulo 2w. The upper bound δ=2d(s−s*) forces both conditions, including strictness. Conversely take s=s*+G/(2dj) for any sufficiently large positive integer j. Then G/δ=j, the radius is δ, and both conditions give a strict match. Fix one such match and apply the winding argument. The pair lights at every sufficiently large L. This test also works at s*=0 with only right-hand regularity.

### Where long return times can occur

Write α=ds/H modulo one, λ=w/(2H), and M=⌈1/λ⌉. Suppose α stays at circular distance at least η>0 from every rational with reduced denominator at most M. Then every starting phase in E has first return time at most M+1/η.

Partition the unit circle into M equal half-open intervals. Two of 0,α,…,Mα lie in the same interval. Their index difference q satisfies 1≤q≤M and 0<β=dist(qα,ℤ)<1/M≤λ. For the nearest integer p to qα, separation from p/q gives β≥qη. The first ⌈1/β⌉ positive multiples of qα form a circular grid with maximum gap at most β. This follows by stepping in increments of +β or −β through one revolution. Every translate of that grid meets the interior of a mouth. Hence the first return takes at most q⌈1/β⌉≤1/η+M excursions. A ray that has already hit a corner cannot provide a strict passage.

The exceptional rational rotations depend only on H/w. Their neighborhoods can contain unbounded return times. The bound counts excursions, whereas 16 bounds the number of branches even inside those neighborhoods. Neither bound forces the prescribed near-end offset into a transmitting branch. The named nonflush pair already misses on an open low-slope interval and succeeds elsewhere by the [two-contact construction](two-arm-second-return.md).

Status: symbolic derivation, unreviewed. No room or slope searches.
