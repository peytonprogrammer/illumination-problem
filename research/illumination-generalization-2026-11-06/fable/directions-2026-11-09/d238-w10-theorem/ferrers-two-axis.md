Advances: T10, Ferrers. The two width tests bound one launch distance, but simultaneous failure does not bound the room's gap ratios.

### Two-axis test for arbitrary source positions

Use the [Ferrers frame and gate formulas](ferrers-route.md). Row widths increase downward as w,u,v,W. Their respective heights are c,d,e,h. Write S=(x,h+e+d+a), T=(z,h−b), with both marks strictly inside the residual cells. Define

    B=w−x, C=u−w, P=v−u, A=z−v,
    l=e+b, L=d+l, D=a+L, α=l/L, β=b/l.

On descent, choose j to place G at F=0 nearest zero. Intersect the third-gate pullback with (−u,u), obtaining an open interval I of length J. Choose i to place R nearest the midpoint of I, where F=R+αE. The actual first-gate interval is K=(−w,w) ∩ (I−R)/α. At fixed i,j the achieved E values are the images of ±x+2wk scaled by L/D and translated by a(z+2ui+2vj)/D. Their largest gap is exactly g=2 max(x,B)L/D. Thus |K|>g suffices, and the earlier interval bound gives

    J ≥ min(2u, u+ve/b),
    |K| ≥ min(2w, J/α, w+J/(2α)−u)   when the latter is positive.

The horizontal version starts at T and swaps coordinates. Its first three widths are h,h+e,h+e+d, its starting ordinate is h−b, and its travels are A,P,C,B. Its last target ordinate is h+e+d+a. Put Lx=P+C+B and lx=C+B. All comparisons are strict where the ray could meet a reflex corner.

### At least one launch distance is bounded

**Claim.** If a≥3L and A≥3Lx, a chord exists on at least one axis. More precisely, put s=min(1,e/b) and r=min(1,C/B). For s≥r the vertical condition a≥3L alone suffices. For r≥s the horizontal condition A≥3Lx alone suffices.

Indeed J≥u(1+s) since v>u. If s=1 then J=2u, and |K|≥w by the displayed bound. If s<1 and s≥r, then r=C/B and u/w=1+C/w≤1+r. Therefore

    w+J/(2α)−u ≥ w−u(1−s)/2
                  ≥ w[1−(1+r)(1−s)/2] ≥ w/2.

The other two terms in the minimum exceed w/2. If a≥3L, then g<w/2 because max(x,B)<w. For the horizontal assertion transpose the room; this exchanges r and s. Thus two failures imply a<3L or A<3Lx. In particular, at least one of the actual targets in the two developed frames is below four times the third width (z<4v or h+e+d+a<4(h+e+d)). This bounds one ratio only.

### Explicit unbounded simultaneous failure

For every integer p≥8, take widths (2p,2p+1,3p+1,3p+3), heights (2,p,1,2p) from top to bottom, and marks S=(1,3p+2), T=(3p+2,1). Reflection in the diagonal exchanges the marks and preserves the staircase, so the two tests agree. The internal ratio d/e=p grows.

Here l=2p, L=3p, D=3p+1, b=2p−1 and a=1. The unique nearest j is 0 since ez<vb. The entire interval (−u,u) passes the third gate: its upper endpoint gives (z+bu)/l=2p+3/2+1/(2p)<v, and its lower endpoint gives a value greater than −u. The unique nearest i is also 0 since dz<ul. Pulling back the second gate now gives exactly

    K=(−2p,(3p+1)/2),   |K|=(7p+1)/2,
    g−|K|=(3p²−22p−1)/(2(3p+1))>0.

Thus even the *actual interval* is narrower than the largest image gap on both axes. Nevertheless the positive source image with k=0 gives E=2. The direct segment has slope −1 and crosses at abscissas 2, p+2 and p+3, all strictly inside the gates. No reflection is needed. This family disproves bounded gap ratios from the two width inequalities; it provides no lower bound on the winding required to light the pair.

### What remains after keeping the offset

For K=(m,n), set f±=(±xL+a(z+2ui+2vj))/D and t=2wL/D. The selected row hits exactly when, for at least one sign,

    f± + t (floor((m−f±)/t)+1) < n.

This tests two representatives on each axis, including when |K|≤g. It removes the whole counterfamily above. It does not test other row choices.

There is also a geometric restriction when both second-gate intervals are full. Vertically, J=2u gives |K|≥min(2w,2u/α,w+ud/l). If D≥2l then g≤max(x,B)(1+d/l)<w+ud/l, and g is smaller than the other two terms. Hence a failure with full J implies D<2l, or a+d<e+b. A horizontal failure with its own full interval similarly implies A+P<C+B. The direct chord then crosses the middle gate strictly inside: its upper clearance is equivalent to (a+d)(z−u)<(e+b)(u−x), the product of those inequalities. Its lower clearance follows from positive endpoints. A nondirect pair in this branch must therefore fail at one of the two outer gates.

**Open case.** After removing direct chords, apply the two exact signed-row tests above. It remains unknown whether both can miss for a family requiring unbounded additional windings. The example here passes both signed-row tests; it settles only the proposed width comparison. No search was run.
