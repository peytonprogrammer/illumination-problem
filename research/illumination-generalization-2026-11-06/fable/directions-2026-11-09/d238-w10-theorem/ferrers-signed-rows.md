Advances: T10, Ferrers staircase LLLLLRLRLR. Proportional gap vectors light the residual placement at every size. Both nearest rows can miss a nondirect pair elsewhere, even when one fixed winding suffices.

## Frame and results

Use descending widths (w,u,v,W), heights (c,d,e,h), and marks (S=(x,h+e+d+a)), (T=(z,h-b)). Write (B=w-x, C=u-w, P=v-u, A=z-v). Assume the marks lie strictly inside the open top and bottom-right cells. The last row width and top row height can take any values that contain the marks.

1. If ((A,P,C,B)=λ(a,d,e,b)) for some positive scale, the pair is lit. This covers proportional placements even when dP>eC. The room itself need not have a diagonal symmetry.
2. A family below misses both exact signed-row tests and admits one fixed winding triple. It lies on the side already covered by d171.
3. In the unrestricted placement, simultaneous signed-row misses imply **both** (a<7(d+e+b)) and (A<7(P+C+B)). The previous estimate bounded only one of these ratios.

The two signed-row tests first round the last winding (j), then the middle winding (i), then try both source signs and all source images. [Gate equations and strict windows](ferrers-route.md) and [nearest-row estimates](ferrers-two-axis.md).

## Proportional gap vectors

Scale each coordinate independently to make (b=B=1). Such scaling preserves reflection at axis-parallel walls, straight lines, and incidence with corners. Put (s=e=C, t=d=P, p=a=A). Then (w>1, u=w+s, v=u+t, z=v+p). For (t≤ s), d171 applies because (dP≤ eC). Assume (t≥ s) below. [d171, chord condition](../d171-review-ferrers-res/review.md).

Write (l=1+s, L=l+t, D=L+p, α=l/L). Let (J) be the length of the middle interval after rounding (j). The unshifted choice (j=0) loses at most ((sp-t)_+) from the upper end of the interval ((-u,u)). Its lower end passes because (sz>0) and (u<v). The nearest (j) maximizes the overlap of two centered intervals under translation. The general estimate also gives (J≥min(2u,u(1+s))).

If (J=2u) and (D≥2l), the selected row hits by the nearest-row estimate. If (D<2l), then (p+t<1+s) and (p<1). The direct line has slope (-1). Its first, middle and last gate abscissas are (x+p, x+p+t, z-1), strictly below (w,u,v), respectively. All are positive.

It remains to handle (0<s<1) and (p≥ t/s≥1). Set (p_*=(t+u(1-s))/s). A lower bound for (J) on ([t/s,p_*]) is (J_0=2u+t-sp). Above (p_*) use its constant terminal value (u(1+s)). The signed image gap is strictly less than (2wL/D). The three terms in the lower bound for the first gate width are
```
2w,    J/α,    w + J/(2α) - u.
```
The first exceeds (2wL/D). The second is at least (uL>2wL/D), since (D>2). For the third, subtract (2wL/D) after replacing (J) by (J_0). The difference is concave in (p) up to (p_*). At the left endpoint, (J_0=2u) and (D≥2l), giving (w+ut/l>2wL/D). Beyond (p_*) the difference increases.

At (p_*) the required inequality reduces, after multiplying by positive denominators, to
```
Q = (2w + u(s+t-1)) (sL + t + u(1-s)) - 4wLs > 0.
```
For an explicit coefficient check, substitute (w=1+U, t=s+V, s=q/(1+q)). Each row lists the coefficients in ascending powers of (q) of the indicated monomial in ((1+q)^4 Q). All omitted monomials vanish.

| Power of U | Power of V | Coefficients |
|---:|---:|:---|
| 0 | 0 | 1, 3, 0, 0, 4 |
| 0 | 1 | 2, 9, 21, 26, 12 |
| 0 | 2 | 1, 6, 13, 12, 4 |
| 1 | 0 | 2, 8, 10, 4, 0 |
| 1 | 1 | 3, 13, 23, 19, 6 |
| 1 | 2 | 1, 5, 9, 7, 2 |
| 2 | 0 | 1, 5, 7, 3, 0 |
| 2 | 1 | 1, 3, 3, 1, 0 |

Here (U,V≥0) and (q>0). The constant coefficient is positive. This proves the strict gate clearance throughout the interval, including the switch between the two bounds.

## A nondirect pair that misses both selected rows

For (e=16n, n≥10), take widths ((16,e+16,e+17,e+20)), heights ((3,1,e,16)), and marks ((15,e+19),(e+19,15)). The room and pair are symmetric under coordinate exchange. The direct segment crosses the top gate level at (x=17>16).

Here (a=A=2, b=B=d=P=1). The unique nearest (j) is (e/2+1), since the unrounded value is (e/2+e/(e+17)). The middle interval is full. Its nearest row has (i=1), since (u(e+1)<(e+3)v+2<3u(e+1)). The resulting first window and the two residues before multiplication by (L/D) are
```
K = (-4-49/(e+1), 16),
E D/L ≡ -9+90/(e+2) or -7+90/(e+2)  (mod 32).
```
For (e≥160) both displayed representatives give (E<-6), while adding one period gives (E>16). By symmetry, the horizontal row misses too.

Take instead (i=0,j=1,k=0) and source image (-15). The gate equations give
```
E = (-9e+76)/(e+4),
F = ((e+1)E+3e+53)/(e+2),
G = (F+ez-2v)/(e+1).
```
Thus (-9<E<0) and (-9<F<4) for (e≥160). The numerator of (G) is positive, and (G<v) is equivalent to (F<e+51). These strict inequalities prove legality for every (n). The size of the nearest (j) grows with (n), although a single fixed winding triple works throughout. At e=160, an exact fold through the four successive strips gives physical abscissas 341/41, 204/41, 7202/41 and 179. The last is the target.

## A bound on both launch distances

Return to arbitrary dimensions and put (l=e+b, L=d+l, L_x=P+C+B, α=l/L). Suppose both selected rows miss. The earlier two-axis estimate gives (a<3L) or (A<3L_x). To show (a<7L), it suffices to assume (a≥3L), so (A<3L_x). Write (s=e/b).

First suppose (C<B), so (u<2w). With (j=0), the middle interval loses at most ((sA-P)_+). If (s≤1/3), then (A<3L_x<3(u+P)) gives ((sA-P)_+≤3su). Combining (J≥(2-3s)u) with (J≥(1+s)u) gives (J≥5u/4). For (s≥1/3), the general estimate already gives (J≥4u/3). Consequently the first window has length greater than (w/4), since its third lower bound is at least (w-3u/8>w/4). The other two terms also exceed (w/4). If (a≥7L), the image gap is strictly below (w/4), a contradiction.

Now suppose (C≥ B). The transposed middle interval is full. Its miss implies (A+P<C+B), hence (z<2u). The following estimate gives a stronger bound in this branch.

**Gate estimate.** If (z≤2u), the chosen first window has length at least (w). When (d+e≥ b), the estimate (J≥min(2u,u(1+s))) gives (J/(2α)≥ u): in the non-full case use (L≥2b). When (d+e<b), the nearest (j) is 0 or 1, since (ez/(2vb)<1). At (E=0,i=0), the second and third gate values are
```
F = d(z+2vj)/L,    G = ((d+e)z-2vbj)/L.
```
For (j=0), (F<u) follows from (z≤2u, d<l), and (G<v) follows from ((d+e)(z-v)<bv). Both values are positive. For (j=1), rounding gives (ez≥ vb), so (s≥1/2, v≤2su, d<(1-s)b). Then
```
d(z+2v-u) < ub(1-s)(1+4s) ≤ ub(1+s) = ul.
```
This proves (0<F<u). Also (G>-v) follows from ((d+e)(z+v)>vb), and (G<0) follows from (z<2v, d+e<b). Thus (i=0) places (F) strictly inside the middle interval. The nearest (i) places it at least as close to the midpoint. Its pulled-back interval contains zero and has length (J/α>w). Clipping to ((-w,w)) leaves length at least (w), proving the estimate. Now (a≥ L) gives an image gap strictly below (w), a contradiction.

Transposition gives (A<7L_x). The result bounds both launch-to-travel ratios. Internal aspect ratios can still grow.

**Open case.** For an unresolved pair, (dP>eC), the two gap vectors are nonproportional, and both launch distances satisfy the strict bounds if both selected rows miss. Whether these misses can require unbounded additional windings in the region outside d171 remains open. The fixed-winding example does not establish such a requirement. All arguments above are symbolic. No parameter or direction search was run.
