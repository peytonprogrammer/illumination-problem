Advances: T10, orthoconvex mask 8052, target matching during the first terminal excursion.

**Result (unreviewed).** For every integer k≥2, some 8052 room admits k−1 consecutive successful returns from T inside the left terminal. Every direct entry from T misses S before escape or a corner. A prescribed ray from S reaches T on its first right-terminal excursion. Thus even arbitrarily many guaranteed returns at a chosen end do not imply target matching there.

“Direct entry” means no horizontal reversal before entry. Each successful return reflects on the solid part of the opening line. An escape crosses that line back into the middle column. The [either-end result](orthoconvex-8052-either-end.md) supplies an entrance interval. The [terminal collar bound](../../../../qclass-closure/bbbb/l1-wide-insertion.md) uses a persistence window and sufficient depth. Here the target lies at fixed depth while the number of returns grows.

## The family

Put A=6k, R=16kA, P=16k and w=k(8k−5). Use the top-to-bottom pattern `#.../####/###./..#.` with grid lines and marks

    x=(0,2,3,3+w,4+w),       y=(0,R−2,R−1,R,R−2+P),
    S=(1,R+10),              T=(3+A,R−8A).

Since w>A and R>8A, both marks are interior. The middle column has height 2 and width 1. The left terminal has width 2 and height P. The right terminal has width w and height R. Its far wall opens only in the topmost unit.

## Every direct left entry misses S

Measure height upward from R−2, the middle floor. S has height 12. Images of T have heights V=2±8A+2Rj. The first gate requires E=V+Aλ in (0,4), on either launch sign. Set λ₀=(2−V)/A. Then λ₀≡±8 modulo 32k and λ=λ₀+ε with |ε|<2/A. The central slope hits the second gate's reflex. For ε≠0 the signed entry height in the left column is

    F = −sign(ε)·2 + (A+1)ε.

This follows by reducing E+λ to (−2,2) modulo 4. After horizontal travel u in the terminal, its unfolded height is uλ₀ plus the error −sign(ε)·2+(A+1+u)ε. For 0≤u≤4k, this error lies strictly in (−2,2), since A+1+4k≤2A.

At return j the horizontal travel is u=4j. Its height lies within 2 of ±32j modulo 32k, the double terminal height. For 1≤j<k the distance of this center from the opening center 0 is at least 32. At j=k the center is 0 and the ray exits. Corner hits can terminate a ray earlier. On each bounded first-gate window, they exclude only finitely many slopes for these k trips: each wall-contact ordinate has nonzero derivative. An open interval therefore survives all k−1 solid returns.

The ray visits the abscissa of S only at odd integral u. At each such visit, uλ₀ is an odd multiple of 8 modulo 32k. Both target images ±12 lie at least 4 from that set. The height error is strictly below 2. Hence no target visit succeeds, on any branch or winding, before the ray leaves the terminal.

## The reverse ray hits the target

Use downward height from R. The source S has height −10 and T has height 8A. Put h=2w+A and launch rightward with downward slope λ=12+ε, where ε=2/(h+2). At the first gate the developed height is 2+ε. At the second, reducing 2+ε+λ modulo 4 gives F=−2+2ε. Both gates clear their corners.

After travel u in the right terminal, the developed height is 12u−2+(u+2)ε. For u<h its difference from 12u lies in (−2,0). At the far wall u=w, the center 12w equals R−10A. The ray therefore hits the solid wall strictly between downward heights 1 and R. On its first return, u=2w, the center equals 2R−20A. Its physical height is strictly between 20A and 20A+2, safely below the opening and above the physical floor. Here R≥32A. At u=h, the correction vanishes and 12h=2R−8A folds exactly to T. The abscissa is 3+A on the outgoing leg after that return. All intermediate roof and floor reflections occur on straight sides.

At k=2 the marks are S=(1,394) and T=(15,288). The physical direction (29,−349) gives downward heights 7622/29 and 6972/29 at the two side contacts, then 96 at T. This is a prescribed exact check. No room or direction search was run.

## What remains open

The example refutes the implication from access or any fixed count of returns to target matching at that end. It leaves open whether one of the two ends always matches for arbitrary gaps. A proof using the entrance theorem must control the target residues at the two ends together, or construct a different itinerary.
