Advances: T10, pyramid. Mask 5111, floor opening during the horizontal source visit.

**Prediction before the test.** Rounding at the last gate should close C≥B. For C<B, the unshifted terminal image should handle a deep extension because both later gates share the lower floor. The test is whether the remaining two early visits require growing winding indices.

**Result.** Every pair of distinct interior points in every positive real realization of mask 5111 is lit. The two later gates share a floor. Their allowable intervals overlap enough to bound the depth of the lower extension on any putative joint miss. The finite certificate then applies.

### Scope and geometry

The [d169 list](../d169-review-d15r3/checks.log) leaves one pair type on 5111. The row widths from bottom to top are e,V,u,w. The grid and marks satisfy 0<x<w<u<e<z<V. Row levels are −q,0,h,U,U+f, where U=h+d. Take S=(x,U+a), T=(z,h−b), with 0<a<f and 0<b<h. Define

    B=w−x, C=u−w, t=e−u, A=z−e,
    L=B+C, K=L+t, D=K+A, Z=U+a, m=q+h, M=q+U.

The vertical sweep agrees with [763](mask763-rounding.md). In the 763 formulas substitute t+A for z−u; then D≤2L implies t+A≤L. Thus any joint miss requires wb>ud and a<d+b<U. In particular d<h, U<2h. For D≤2L the vertical list hits. This uses the 761 certificate for C≤3B and the elementary wide-column argument for C>3B. Hence assume D>2L.

### Horizontal rounding

Sweep left from T through [0,h], [−q,h], [−q,U], [−q,U+f]. The first gate shares a roof, the next two share the floor −q. Develop from v=σ(h−b)+2hk to Z+2mi+2Mj. Subtract 2mi at the second gate and another 2Mj at the third. Interpolation gives

    E=(Kv+A(Z+2mi+2Mj))/D,
    F=αE+(t(Z+2Mj)−2miL)/K,     α=L/K,
    G=βF+(CZ−2MjB)/L,            β=B/L.

Use the windows 0<E<2h, −2q−h<F<h, −2q−U<G<U. They allow a reflection at the shared wall and exclude its opposite reflex endpoint on each side of the developed copy. At the successive gates both local folds equal h−|E−h|, −q+|F+q|, and −q+|G+q| respectively. At a shared-wall contact the matching one-sided velocities implement one smooth reflection. The last segment from G to Z can reflect once at −q. The target lies below the final roof. Thus each strict witness gives a legal chord. At fixed i,j the E-spacing is 2hK/D.

If I is the open interval of F allowed by both later gates, let W be its length. Choose i to put F evaluated at E=h nearest the midpoint of I. Its error is at most mα. The pullback of I to E has length W/α and midpoint within m of h. Its intersection with (0,2h) has length at least

    min(2h, W/α, h+W/(2α)−m)

when this bound is positive. The claim follows by comparing half-lengths and midpoint separation. A length greater than 2hK/D guarantees a source winding k.

**C≥B.** Choose j so that G at F=−q is nearest −q. Its error is at most Mβ, and the pulled-back third window extends at least MC/B from −q in both directions. This exceeds m, since C≥B and M>m. Thus W=2m. The first two length bounds exceed 2hK/D because D>K and m>h. The last equals h+mt/L ≥ hK/L > 2hK/D. A chord follows.

**C<B.** Choose j=0. The lower third-gate bound is automatic throughout the second window since G=(BF+CZ)/L and F>−2q−h. The upper third-gate bound requires F<U−aC/B. Consequently

    I=(h−2m,h−δ),   δ=max(0,aC/B−d),   0≤δ<h.

The strict upper bound on δ uses a<U and C<B. Here W=2m−δ>h. Hence W/α>hK/L>2hK/D, and 2h>2hK/D. The last length bound equals h+mt/L−δK/(2L). If δ=0 it is at least hK/L. For δ>0 it exceeds hK/(2L), which suffices when D>4L. Any residual therefore satisfies aC>dB and 2L<D≤4L.

**Depth bound in the residual.** For q≥6h choose i=1, j=0. The condition F∈I gives the following interval for E before clipping to (0,2h):

    h−t(2m+Z−h)/L < E < h−δ+2m−t(Z−h+δ)/L.

Here t<3L since D≤4L and A>0. Since a<d+b<U<2h, we have a<2h. Together with d<h and δ<h this gives Z−h+δ=d+a+δ<4h. The upper endpoint exceeds 2m−12h≥2h. After clipping, the length is min(2h,h+t(2m+Z−h)/L). Both terms exceed 2hK/D: the first uses D>K, and the second uses 2m+Z−h>h and D>2L. This rounds k for every q≥6h.

### Finite certificate

A joint miss now requires all seven inequalities

    wb>ud, a<d+b, C<B, D>2L, D≤4L, aC>dB, q<6h.

Set X=(x,B,C,t,A), Y=(a,d,b,h−b,q). Replace their products by 25 independent positive reals. For each inequality involving lengths on only one axis, multiply by each positive component of the other axis. Keep both bilinear inequalities directly. This enlarges the set of possible simultaneous misses.

The [generator](verify_5111.py) lists 11 vertical and 17 horizontal witnesses. For horizontal witnesses j=0 throughout. For each, it uses the six margins obtained by multiplying the three strict windows by D. The vertical witnesses use the reviewed 761 margins with total horizontal gap beyond u equal to t+A. Every margin is bilinear, so expansion on the coordinate unit vectors gives its exact coefficients. For each witness assert that at least one margin is nonpositive. Z3 5.4.1 and cvc5 1.4.2 both return unsat on the [resulting input](mask5111-remainder.smt2). cvc5 checked its proof. Run `python3 -B verify_5111.py | cmp - mask5111-remainder.smt2` to reproduce the file.

The analytic cases include equality at C=B, δ=0, D=2L, D=4L, and q=6h. The certificate excludes the rest. This completes the residual placement; d169 covers the other position types.

**Named control.** With (w,u,e,V;q,h,d,f;x,z,a,b)=(8,13,20,40;2,5,1,6;1,35,4,4), exact replay of the retained witnesses hits vertically at numerators −68, −52, 50 and horizontally at 33. No room or parameter search was run.

For a depth-bound control, increase only q from 2 to 30=6h and translate native ordinates accordingly. The choice (i,j,k)=(1,0,−6), σ=+1 gives numerator 139. The exact horizontal sweep reaches S.
