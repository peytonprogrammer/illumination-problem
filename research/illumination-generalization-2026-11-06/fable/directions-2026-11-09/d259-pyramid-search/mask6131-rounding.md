Advances: T10, pyramid. Mask 6131, rounding across three gates.

**Prediction before the test.** Two successive nearest-integer choices should work when both middle visits are long. In the old p-family the first middle visit has width one. I predict that deepening the lower extension there forces the slope of every one-pass witness to grow, even after using both middle periods. I will test a prescribed chord if the arithmetic gives one. No parameter sweep.

**Result.** Every pair of distinct interior points in every real realization of mask 6131 is lit. Two successive choices of a winding and a final choice of the source image cover the long visits. The predicted obstruction did not survive this rule. A finite certificate covers the remaining region.

### Geometry and first reductions

Use the [763 notation and proof](mask763-rounding.md). The bottom-to-top row widths are e,V,u,w with w<e<u. Levels are −q,0,h,U,U+f, with U=h+d. The residual marks are S=(x,U+a), T=(z,h−b), with 0<x<w, u<z<V, 0<a<f, and 0<b<h. The [d169 list](../d169-review-d15r3/checks.log) leaves only this pair type. Set

    A=z−u,   B=w−x,   C=u−w=c+t,   c=u−e,   t=e−w,
    L=B+C,   l=B+t,   D=A+L,   Z=U+a,   M=q+U.

The vertical visits are identical to 763. A joint miss requires wb>ud and a<d+b<U. Since w<u, the inequality wb>ud gives b>d. Thus d<b<h and U<2h. For D≤2L the vertical list hits: when C≤3B use the reviewed 761 certificate; otherwise use the wide-column argument of mask763-rounding.md.

### Three horizontal gates

Sweep left from T, visiting [0,h], [0,U], [−q,U], [−q,U+f]. The gate at u shares a floor, the gate at e shares a roof, and the gate at w shares a floor. For source image v=h−b+2hk and endpoint image Z+2Ui+2Mj, subtract 2Ui at the second gate and another 2Mj at the third. Interpolation gives

    E=(L v+A(Z+2Ui+2Mj))/D,
    F=R+αE,       R=(c(Z+2Mj)−2Ui l)/L,   α=l/L,
    G=βF+tZ/l−2Mβj,                         β=B/l.

Sufficient open windows are |E|<h, |F−U|<U, |G+q|<M. In these windows the two local folds equal |E|, U−|F−U|, and −q+|G+q| at their respective gates. At a shared-wall contact the matching one-sided velocities implement one smooth reflection. The opposite endpoints are reflex and are excluded. At w the remaining segment runs to the actual Z; it can reflect once at the shared floor. Strict heights and monotone axial travel exclude other corners.

Choose j so G at F=U is nearest −q. The error is at most Mβ. Let I be the interval of F allowed simultaneously by the second and third windows. Its length W satisfies

    W ≥ min(2U, U+Mt/B).

Indeed the third window, pulled back to F, extends from U by at least Mt/B on the nearer side and at least M/β>U on the farther side. Intersect it with (0,2U). Choose i to place R nearest the midpoint of I; the error is at most Uα. The allowable E interval is (−h,h) intersected with (I−R)/α. The latter has midpoint of absolute value at most U. The intersection therefore has length at least

    min(2h, W/α, h+W/(2α)−U)

whenever this bound is positive. This follows by writing the two radii and their center separation. At fixed i,j the E-spacing is 2hL/D, so an open interval strictly longer than that spacing admits a source winding k.

* If W=2U, the bound exceeds h since α<1 and U>h. Thus D>2L suffices.
* Otherwise W≥U(1+t/B) since M≥U. Hence W/α≥UL/B. If C≥B, the length bound is at least h; D>2L suffices. If B/2≤C<B, the last term is at least h−U/4>h/2, and the other terms exceed h/2. Thus D>4L suffices.
* If C<B/2 and D>4L, set i=j=0 and choose 0<E<h/2. The 763 direct middle segment ends at G=(CZ+BE)/L<U since E<U−aC/B. Between the gates at u and w both endpoint heights lie in (0,U); the extra crossing at e stays above zero and misses its reflex.

### Finite remainder

It remains to exclude a joint miss for C<B and 2L<D≤4L. The [generator](verify_6131.py) uses the same 16 positive products and vertical gate margins as the [763 certificate](verify_763.py). It imposes wb>ud, a<d+b, C<B, A>L, and A≤3L. Each one-axis inequality is multiplied by each positive component of the other axis. The 19 vertical witnesses are listed in the generator. The three horizontal witnesses have i=j=0, source images σ(h−b)+2kh, and (k,σ) equal to (−1,−1),(−1,+1),(0,−1). Their margins are DE, hD−DE and UD−DG. When they are positive, G=(CZ+BE)/L>0 and the middle segment stays in (0,U) through the extra gate. These witnesses are legal for every e in (w,u).

Every simultaneous miss would give a feasible point of the relaxed linear system. Z3 5.4.1 and cvc5 1.4.2 both returned unsat, and cvc5 checked its proof. To regenerate the [input](mask6131-mid.smt2), run `python3 -B verify_6131.py | cmp - mask6131-mid.smt2`. The argument includes equality at D=2L, D=4L, C=B/2 and C=B. This concludes the residual placement; d169 supplies the other placements.

**Named control.** With (w,e,u,V;q,h,d,f;x,z,a,b)=(8,10,13,40;2,5,1,6;1,35,4,4), the finite witnesses replay vertically at numerators −68, −52, 50 and horizontally at −21. No room or parameter search was run.

The successive rounding rule also replays on the earlier p=24, q=2 room: (j,i,k)=(13,0,−248) gives horizontal numerator 4786 in the bottom-origin frame. This tests the derived winding choice separately from the coordinator's numerator 376.
