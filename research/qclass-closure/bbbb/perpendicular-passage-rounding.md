# Rounding a path through perpendicular passages

**Prediction before arithmetic.** The ideal slope magnitude is √(a/b). I expect that rounding the two corridor reflection counts independently can miss a mouth even when both counts have the correct order. Test the chamber centers first. Test whether a joint rounding rule also reaches the target and avoids every corner.

**Payoff and stopping rule.** A construction at the predicted order would match the two-passage lower bound up to a constant. If the proposed rounding fails, identify the exact simultaneous constraints and the scope of the failure. A miss for one path construction cannot establish darkness.

**Closest prior work.** The induction skeleton gives the room and the lower bound. The one-door construction matches a single signed exit phase. The perpendicular second passage imposes a condition on the reciprocal slope. [Two-passage room](compactness-induction.md) · [Shrinking doors and chains](shrinking-door.md)

## Result

For an explicit infinite family of width pairs, one rounding rule lights the centers using fewer than 8/√(ab) reflections. The family includes b comparable to a². Each example also has an open neighborhood of successful widths.

The same rule misses on the prescribed widths a=1/n, b=1/n² for infinitely many n. A parity argument rules out the desired order for **every** choice of winding integers in the particular construction below on that sequence. Other itineraries and illumination of arbitrary marks remain open.

## Construction at the predicted order

Use S=(1,1) and T=(4,4) in the induction note's three squares of side two. The horizontal and vertical corridors each have length one. Count a hit on a horizontal wall as one vertical velocity reversal, and conversely.

Choose integers l≥2 and K≥1. Define

    q=4l,    p=2Kq+1,    s=p/q,    I=Kl,
    a=s/(2I),                 b=1/(2Is).

Then s=√(a/b) and 1/√(ab)=2I. Both widths are below one. The identity a=4p/[q(p−1)] gives 2/q<a<6/q. Given these widths, recover q as the nearest multiple of four to 4/a, and K as the nearest integer to √(a/b)/2. Indeed 4/a=q−q/p and √(a/b)/2=K+1/(2q). Launch from S to the right and up at slope s.

A complete horizontal corridor traversal adds vertical travel s=2Ia. After 2I smooth reflections the ray exits with its entry height and vertical sign. Likewise, 1/s=2Ib restores the abscissa and horizontal sign in the vertical corridor. Thus, for this trajectory, delete the two corridor lengths and identify their mouths. The three squares now meet at centered openings. This operation retains both the position and direction required to reinsert each passage.

In the three squares let u run from 0 to 2. Unfold from S with horizontal and vertical displacements qu and pu. A square side occurs at odd integral displacement in its normal direction. The distance from the midpoint along that side is the distance of the transverse displacement from the nearest even integer.

- **First opening.** The ray first meets a vertical side at u=1/q. Its displacement from the midpoint has magnitude 1/q. Since 2/q<a<6/q, it crosses strictly inside the horizontal opening. At a subsequent vertical contact qu=d with 3≤d<q odd, the transverse distance is d/q. Indeed pd/q=2Kd+d/q. Every such contact clears the opening and its lips.
- **Second opening.** A horizontal contact has pu=e odd. If 0<e<2p and e≠p, the distance of qe/p from an even integer is at least 2/p. The numerator of that difference is even, and coprimality rules out zero. Since b=4q/[p(p−1)]<4/p, every such contact clears the vertical opening. At e=p the transverse displacement is q, an even integer. Because p≡1 modulo four, the ray meets the middle square's roof at the opening center. It crosses to the upper square. All subsequent contacts before the endpoint miss the opening by the same bound.
- **Corners and target.** Simultaneous square-side contacts would require qu and pu both odd integers. Coprimality would then force u to be an integer, but q is even. At u=2 both displacements are even. The ray is at the center of the upper square, which becomes T when the corridors are restored. All four mouth crossings are interior.

The square motions encounter q vertical sides and p horizontal sides. Two encounters cross openings. The corridors add 4I reflections in total. The exact count is p+q−2+4I≤16I−1<8/√(ab). The earlier lower bound is 2/√(ab)−2. For l=2, K=1 the widths are 17/32 and 2/17, the slope is 17/8, and the count is 31. Taking l=K² with K growing gives a proportional asymptotic relation b∼a²/4.

## The rounding rule off the exact family

Prescribe the same chamber itinerary. Enter the horizontal passage on the first right-wall visit. Keep the transverse sheet at each corridor exit, with 2i and 2j reflections respectively. Cross the middle roof at developed vertical displacement p. At the target require the developed square-grid displacements to be 2q and 2p. This midpoint condition is a choice of itinerary.

Recover q and K by the preceding rounding rule, with K at least one, and set p=2Kq+1. Round s₀/(2a) and 1/(2s₀b) to the nearest integers i,j, where s₀=p/q. Then match the endpoint exactly by using

    s=(2p+1+2ia)/(2q+1+2jb),
    δᵧ=s−2ia,                 δₓ=1/s−2jb.

Here δᵧ is the signed unfolded displacement left by the horizontal corridor after subtracting its full transverse periods. The vertical corridor similarly contributes δₓ. If X is the total horizontal travel in the squares, the endpoint equations are X+δₓ=2q and sX+δᵧ=2p. They give the displayed slope. All formulas are in the increasing unfolded coordinates.

At the middle roof the first corridor has contributed δᵧ. The horizontal displacement there is (p−δᵧ)/s. Relative to the intended midpoint image q, the entry and exit offsets of the second passage are therefore

    entry = −(δₓ+δᵧ/s)/2,      exit = (δₓ−δᵧ/s)/2.

Both lie inside the lips on the prescribed sheets precisely when

    |δₓ| + |δᵧ|/s < b.                                      (1)

This tests the two lips at this passage. Earlier contacts must also miss every unintended opening. Independent nearest-integer rounding minimizes each error at s₀. It does not enforce their sum at the slope required by the target.

At each constructed example, all contacts satisfy strict inequalities and all rounding choices are interior to their rounding intervals. The adjusted slope and the finite list of contacts vary continuously with a,b. Hence the same rule works on an open neighborhood of each example, with the same count. Shrinking that neighborhood preserves the strict upper bound 8/√(ab). No uniform size for these neighborhoods is asserted.

## Exact failure at the named widths

Let c≥6 be even, n=c², a=1/n, and b=1/n². Then q=4n, K=c/2, p=cq+1. Rounding gives 2ia=c and 2jb=1/c. For the latter, the unrounded j lies below the integer c³/2 by less than 1/8. The adjusted slope is s=c+δ with δ=2/(2q+1+1/c). Hence δᵧ=δ and δₓ=−δ/(cs). The entry offset has magnitude (c−1)δ/(2cs). This exceeds b/2 exactly when 2c³(c−5)>c+3, which holds for c≥6.

For example, c=6 gives a=1/36 and b=1/1296. The intended entry misses the midpoint by 5/10422, greater than the available half-width 1/2592. If an earlier contact changes the itinerary, that also defeats the prescribed construction.

## Why changing the winding integers cannot repair the rate

Keep the first right-wall entry, both even corridor reflection counts, and the middle-roof crossing at p with target images 2q and 2p. Allow arbitrary positive integers q and odd p for which q represents the second mouth center (q even). The center-pair endpoints stay fixed. Consider all integers n→∞ on the exact sequence a=1/n, b=1/n².

Suppose a path of this form has at most C/√(ab) reflections for a fixed C. The horizontal corridor alone gives s≤a(C/√(ab)+1), so sb/a→0. At the first right wall the source requires |s−m|<a/2 for an even integer m. Condition (1) gives |s−2ia|<sb. Since m is an integer multiple of 2a, the spacing 2a forces 2ia=m for all sufficiently large n.

Put δᵧ=s−m. Substitution in the endpoint equation yields

    2(p−mq) = (2q+1)δᵧ − sδₓ.

The left side has magnitude at least two by parity. The right side has magnitude strictly below (2q+1)sb by (1). Thus (2q+1)s>2/b. The ray's actual total vertical travel, including both corridors, is s(2q+1+2jb)>2/b. Each leg between consecutive horizontal-wall reflections contributes at most the room's height, five. Therefore Nₕ>2/(5b)−1. At b=a² this grows faster than C/√(ab), contradicting the assumed rate.

The stopping condition applies to this entire midpoint construction. The obstruction uses the arithmetic spacing at the first mouth, the two strict lip inequalities at the second, and the parity of the endpoint images. A different roof visit, a later first entry, an odd corridor reflection count, or a repeated traversal changes those equations. The calculation gives neither a dark pair nor a criterion separating 20 walls from 22.
