Advances: L1, two separating strips with equal periods. A one-reflection passage through a rectangular joining chamber gives an explicit sufficient condition for lighting at every sufficiently large common length. The recorded eight-reflex pinned pair is lit at every positive length.

D256 rated the phase criterion and the all-length eight-reflex pair SOUND. It rated the mirror-partner claim SOUND WITH GAPS. The verdict applies to the 2026-11-29 01:12 PST snapshot. This revision specifies the grid, launch sector and endpoint conventions. [D256 review](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/review.md)

### Match both traversals

Two horizontal arms have common width w and common length L. Their far mouths lie on the same vertical side of an empty rectangular chamber of depth d. Measure their lower endpoints at heights a and b, with b > a+w. The empty chamber's vertical extent contains [a,b+w], and its opposite wall spans both mouths. Each near end and its mark stay fixed as L varies.

Use positive slope magnitude s. In an arm, record a physical height y relative to its floor as phase +y or −y modulo 2w, according to the sign of the forward vertical velocity. The phase advances by Ls on each traversal, including the return to the left. On an open slope interval suppose regular end legs give continuous phase representatives A(s) at entry to the lower arm and B(s) required at exit from the upper arm. Both near-mouth hits must be strictly inside, with the specified velocities. A backward leg from the target uses reversed velocity when defining B.

Let u denote the arrival height in the lower far mouth, with upward velocity. One smooth reflection on the opposite vertical wall carries the ray to height u+c in the upper mouth, still moving upward, where c(s)=2ds−(b−a). The exact conditions for this passage are

    0 < u < w,     0 < u+c < w,
    u ≡ A+Ls (mod 2w),     B ≡ u+c+Ls (mod 2w).

The entire chamber passage stays between its two endpoint heights. Eliminating Ls gives u ≡ (A+B−c)/2 modulo w. In particular, at s*=(b−a)/(2d) the far mouths align. If the two regular near-end legs exist there and A(s*)+B(s*) is nonzero modulo 2w, this congruence has a representative strictly between 0 and w. Both far-mouth inequalities then hold.

More generally, any slope satisfying the two strict inequalities with such a representative suffices. Choose the same integer multiple of w to define a continuous u(s) on a closed interval [s₋,s₊] of positive width δ where the inequalities and legs persist. Write f=A−u. If Lδ ≥ 2w + |f(s₊)−f(s₋)|, the range of Ls+f(s) contains a multiple of 2w by continuity. At that slope both original phase equations hold. This proves the tail. The alignment test assumes regular end legs at the specified slope. The sealed-end theorem alone gives no such guarantee at a prescribed rational slope. [Sealed-end result](README.md)

### The eight-reflex pair at all lengths

Use the [two-arm chart](l1-minimal-ray.md) with S=(0,2) and T=(0,8). The arms extend from x=1 to x=1+L with apertures (0,4) and (6,10). The chamber reaches x=9+L. For the two direct end legs, A=2+s and B=2−s. Thus c=16s−6 and u=5−8s. Both far-mouth heights lie strictly inside precisely when 1/8 < s < 5/8. The near legs clear their gates throughout this interval.

The remaining winding equation is (L+9)s−3 = 8k. For 0 < L ≤ 7, take k=0. For L > 7, the slopes (3+8k)/(L+9) have spacing strictly below 1/2, the width of the admissible open interval. Hence some integer k works. At the far wall the ray reaches physical height u+8s=5. Its return reaches the upper mouth at physical height 5+8s. All corridor bounces lie on smooth walls because both mouth hits are strict. At L=15 the endpoint slope 1/8 reaches the reflex corner (1+L,4). The spacing proof always supplies a strictly admissible choice when the direct slope fails. This proves the billiard result for every real L > 0. The lattice-room conclusion uses positive integer L.

The previous direct chord covered L < 15. The added windings cover the entire tail for this pair. The proof leaves open general end placements where the alignment slope hits a corner or the only matched phases land at mouth endpoints. [Previous short-length bound](l1-flat-collapse.md)

### Mirror partners with an arbitrary far chamber

Suppose a horizontal reflection σ exchanges the arms and their near chambers. Cut the room on the symmetry axis and keep the half containing the interior lattice mark S. Assume this half consists of a fixed near chamber A, one straight horizontal arm of width w and length L, and a fixed far chamber D. Assume the joined half-room is strictly simple and sealing the mouths gives strictly simple chambers. First use the unit lattice and an integer symmetry ordinate. Take a seam endpoint E in D on a smooth vertical wall of the full room. It is a lattice point and a convex corner of the half-room.

Then S lights σS whenever

    m = 4 max(area A, area D),    T = 1 + F_(3m−1),    L ≥ 4wT²,

where F₀=0 and F₁=1. The bound works for every interior lattice S in A. The far chamber may have reflex corners. For a half-integer symmetry ordinate, scale y by two before applying the bound. Axis scaling preserves specular reflection at orthogonal walls. In original horizontal units L stays the same. Substitute w′ = 2w and m′ = 8 max(area A, area D), using the original half-chamber areas.

To see the endpoint extension of d124, launch its backward ray from E through the unique inward quadrant. The starting square belongs to the sealed chamber D, with the seam as a mirror. Choose the copy in which the inward launch develops with both components positive. Disregard the time-zero contact at E. D124 proves that its hit set at index 3(M−1) contains every starting square for M = 4 area(D). Its portal bound therefore applies to this incident square and counts only positive horizontal travel. The common slope interval through the first hit excludes all subsequent grid vertices on both end legs. The same phase sweep therefore joins S to E in the half-room, with a transverse arrival and no earlier corner contact. E is used only as an endpoint. [D124 portal proof and threshold](effective-chamber.md)

Unfold each earlier contact with the artificial seam into the full room. The prefix still ends at E because σ fixes E. If its incoming velocity is v, the reflected reverse prefix starts with −Dσ(v). This equals specular reflection of v in the vertical wall at E. The two prefixes therefore form one legal billiard path from S to σS. [Seam-end continuation](l1-seam-parity.md)

This deduction supplies the missing prefix for these mirror partners without prescribing a rational alignment slope. Its threshold depends on the fixed chambers. For two unrelated endpoint marks the reflected reverse prefix ends at σS, so that case remains open.
