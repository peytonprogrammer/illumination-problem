Advances: T10, exact terminal winding selection for masks 8052 and 6623.

**Prediction before testing.** Two simultaneous gate inequalities should decide a fixed terminal-return branch. Equal terminal periods and separated mark offsets should give a stacked-hall miss.

**Result.** The criterion misses a placement in each mask. Both placements admit a chord with one reflection of the relevant velocity component once the ray can leave a terminal through another opening. In 5964 the obstruction survives those extra itineraries.

## Exact simultaneous approximation

Use positive horizontal travels U and V from the mouths to their respective marks. For terminal widths l,w and inward mark offsets B,A, their possible values are

    U ∈ 2lℤ ± B,     V ∈ 2wℤ ± A,     D = U+C+V,

where C is the passage width. Let N be the developed vertical travel for the chosen branch. The chord has slope magnitude p=N/D. If a gate has center c and radius r, a predicted height E clears it exactly when |E−c|<r. Apply this to both gates **with the same D**. The centers and radii below include any first-return restrictions. An empty interval rejects that winding.

**8052.** Use the coordinates of the [terminal-return lemma](terminal-return-lemma.md). The left mark has height z, the right mark has height −β, and both mouths span (0,H). The right far wall opens above d. For descending entry and exit, choose j≥0 and N=z+β+2Hj. Form the gate intervals

    J_L = (0,H),    with lower bound raised to max(0,H−2lp) if U>2l;
    J_R = (0,H),    with upper bound reduced to min(H,d+wp) if V>w,
                    and further reduced to at most 2wp if V>2w.

Write c_L,r_L and c_R,r_R for their midpoints and half-widths. The exact existence criterion is that some admissible U,V,j satisfy

    max( |NU − (z−c_L)D|/(r_L D),
         |NV − (β+c_R)D|/(r_R D) ) < 1.                         (1)

Indeed, the mouth heights are e=z−pU and f=pV−β. Their difference is Cp−2Hj. Folding the connector matches both heights and velocity signs. The terminal inequalities put each earlier side contact on solid wall. This proves both directions for strict entries, one connector traversal and vertically monotone terminal legs with the specified signs. At z≥H those terminal signs are forced. For z<H there is one additional sign branch. If e>z, the forward ray enters the connector rising and must exit descending. Then e=z+pU and e+Cp=2H(j+1)−f, so take N=2H(j+1)−z+β, j≥0. Use (1) with z−c_L replaced by c_L−z and J_L=(0,H). Require U<2l: an earlier left mouth return lies strictly between the two positive heights z and e<H, inside the opening. The right interval stays the same. The two signs exhaust regular strict-entry, single-traversal paths with vertically monotone terminal legs. The approximation permits arbitrary middle windings in either branch.

**6623.** Place the passage at [0,C] on the common floor. Write a,b for the mark heights and N=a+b. The floor image has abscissa ξ=aD/N−U. At a column endpoint x with adjacent roof height h, the criterion is

    |N(U+x)−aD| < hD.                                            (2)

Impose (2) at both ends of each column. For a pivot between the mouths also impose 0<aD−NU<NC. If U>2l require pξ+2lp above the left lip. If V>2w require p(C−ξ)+2wp above the right lip. These are simultaneous strict linear inequalities in U,V after multiplication by D. Folding y=p|x−ξ| proves necessity and sufficiency for this branch. All winding indices are included.

There is also a useful elimination before the roof tests. The pivot condition alone gives

    |bU−aV−(a−b)C/2| < (a+b)C/2.                                (3)

For integral data and fixed signs the values of bU−aV form a residue class modulo gcd(2bl,2aw). Every value in that class admits positive U,V by a common positive shift of the indices. Thus distance to that residue class decides (3) exactly. The roof and wall tests still use the actual U,V.

## Mask 5964 control

At levels (0,2,8,9,17), S=(1,9), T=(9,1), put λ=|dx/dy|. The first width-nine row must take a mark one unit from the left wall into the rightmost unit. The bottom row needs the leftmost unit. Allowing closed gates enlarges their phase windows to

    dist(λ,9+18ℤ) ≤ 2,     dist(tλ,18ℤ) ≤ 2.

Here t=1 for direct descent and t=3 for a floor return. Both are odd. The centers differ by nine and the radii sum to at most 2t+2=8. A roof return requires λ within two of 18ℤ. On descent from that roof the ray starts the critical unit in [0,2], so it still lies within four of the left wall. The gate starts at eight. Transposition exchanges the marks. This checks both axes, arbitrary side windings, and all locations of a single axial reversal. [5964 coordinates and corner rules](mask5964-floor-return.md)

## Mask 8052, a covered region and a miss

The following winding rule works for all z≥H when dC/H ≥ |w−2A|, including all centered right marks. Take j=0 and t=1/p. Let U be the first positive left image strictly above (z−H)t and V the first positive right image strictly above βt. Write ε=U−(z−H)t and η=V−βt. The maximum successive gaps give

    0<ε≤2 max(B,l−B)<2l,     0<η≤2 max(A,w−A)=w+|w−2A|<2w.

Solve Ht−C−ε−η=0. At t=C/H the expression is negative. At t=(C+2l+2w)/H it is positive. Between image changes it increases with slope z+β. At an image change it jumps downward. There are finitely many jumps on this interval. Consequently it crosses zero inside a continuity interval. When z=H, U=B stays constant and the same reasoning applies.

At the root, e=H−ε/t=(C+η)/t and f=η/t are interior. The left return clears H, and the right return lies below zero. Since t>C/H, η<w+dt, so the right far wall contact lies below d. This proves (1). For the named centered example l=4,C=2,w=8,H=4,d=1,z=24,β=5,B=2,A=4, the images U=34,V=12 give p=29/48. The exact replay reaches T in nine reflections.

**Equal-shoulder obstruction.** At z=H, the following sufficient inequalities exclude every winding in (1):

    C<B,    HA<β(B+C),
    (H+β)(w−A) > (β+d)(2l−B+C+2w−A).                            (4)

A left leg lasting more than 2l returns to the mouth below the mark, hence below H. It escapes. Only U=B and U=2l−B remain. Since p≤H/U, Cp<H. Any j≥1 needs Cp=e−f+2Hj≥H. With j=0 and V=A the right entry lies below zero by (4). Every other positive image satisfies V≥2w−A. Its first far-wall contact has height

    (H+β)(V−w)/(U+C+V)−β.

This increases with V and decreases with U. Its minimum exceeds d by (4), so the ray enters the appendage. The strict margins also exclude repairs by a smooth gate-end contact.

Take x-levels (0,40,41,1041,1044), y-levels (−3,0,1,10,12), S=(20,10), T=(42,−1). Here U is 20 or 60. At V=1 the entry is negative. At V≥1999 the far-wall contact is at least 11·999/2060−1>1. This is one of the three residual rank placements. A different one-return chord actually uses the appendage. Its displacement (2026,−11) reflects at x=1044 and ends at T. The crossing heights there and on both visits to x=1041 lie strictly between 1 and 10.

## General-width stacked hall, a miss even with a free pivot

Use mask 6623, x-levels (0,12,13,14,38), y-levels (0,1,127,130,132), S=(3,128), T=(19,128). The widths are l=12,w=24,C=2 and the inward offsets are B=9,A=5. Equal mark heights reduce (3) to |V−U|<2. But V−U is congruent to ±5±9 modulo 24. Its least possible absolute value is four. No winding puts the floor contact between the two mouths.

Moving the pivot elsewhere still fails **if the right terminal must retain the ray until T**. Crossing the width-one, height-one low column with at most one floor reflection requires p≤2. Its entry and exit heights sum to at least p if the pivot lies inside; without that pivot their difference has magnitude p. The next unit therefore ends at height at most three. Before the first return to the right mouth the ray travels at most 48 horizontal units. Its height remains at most 3+48·2=99. It can neither reach T at 128 nor reflect on the mouth wall above 127. Re-entry into the preceding column is mandatory for this left-to-right passage.

One floor bounce nevertheless lights the pair. From (13,0) take the two upward velocities (−2,1) and (2,1). At y=1 the two rays lie at x=11 and x=15. The left ray then folds in [0,12]. At y=128 the fold of 13−256 is 3. The right ray folds in the combined interval [13,38] up to y=127, where it reaches x=17 moving right. It reaches x=19 one unit higher. Every intermediate wall hit in these open bands is smooth. The exact replay counts 32 reflections, one on the floor.

## Scope and replay

The first failures are equal-shoulder 8052 and equal-height terminal marks in 6623. Both need a change of itinerary. Neither needs a second axial reversal of the kind tested. Only the 5964 control here proves a two-reversal lower bound on both axes. A classification by the number of returns must allow crossing a terminal mouth more than once.

The three prescribed displacements above used the existing d57 tracer via [check_terminal_return.py](check_terminal_return.py). From this directory, the following reproduces the three regular arrivals (9, 1, 32 reflections respectively).

```python
from check_terminal_return import replay
replay(8052,(0,4,6,14,17),(-8,0,1,4,28),(2,24),(10,-5),(48,-29))
replay(8052,(0,40,41,1041,1044),(-3,0,1,10,12),(20,10),(42,-1),(2026,-11))
replay(6623,(0,12,13,14,38),(0,1,127,130,132),(3,128),(19,128),(-512,-256))
```
