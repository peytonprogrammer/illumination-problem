Advances: L1, two separating strips with equal periods. A one-reflection passage through a rectangular joining chamber gives an explicit sufficient condition for lighting at every sufficiently large common length. The recorded eight-reflex pinned pair is lit at every positive length.

### Match both traversals

Two horizontal arms have common width w and common length L. Their far mouths lie on the same vertical side of an empty rectangular chamber of depth d. Measure their lower endpoints at heights a and b, with b ≥ a+w. The opposite wall spans both mouths. Each near end and its mark stay fixed as L varies.

Use positive slope magnitude s. In an arm, record a physical height y relative to its floor as phase +y or −y modulo 2w, according to the sign of the forward vertical velocity. The phase advances by Ls on each traversal, including the return to the left. On an open slope interval suppose regular end legs give continuous phase representatives A(s) at entry to the lower arm and B(s) required at exit from the upper arm. Both near-mouth hits must be strictly inside, with the specified velocities. A backward leg from the target uses reversed velocity when defining B.

Let u denote the arrival height in the lower far mouth, with upward velocity. One smooth reflection on the opposite vertical wall carries the ray to height u+c in the upper mouth, still moving upward, where c(s)=2ds−(b−a). The exact conditions for this passage are

    0 < u < w,     0 < u+c < w,
    u ≡ A+Ls (mod 2w),     B ≡ u+c+Ls (mod 2w).

The entire chamber passage stays between its two endpoint heights. Eliminating Ls gives u ≡ (A+B−c)/2 modulo w. In particular, at s*=(b−a)/(2d) the far mouths align. If the two regular near-end legs exist there and A(s*)+B(s*) is nonzero modulo 2w, this congruence has a representative strictly between 0 and w. Both far-mouth inequalities then hold.

More generally, any slope satisfying the two strict inequalities with such a representative suffices. Choose the same integer multiple of w to define a continuous u(s) on a closed interval [s₋,s₊] of positive width δ where the inequalities and legs persist. Write f=A−u. If Lδ ≥ 2w + |f(s₊)−f(s₋)|, the range of Ls+f(s) contains a multiple of 2w by continuity. At that slope both original phase equations hold. This proves the tail. The alignment test assumes regular end legs at the specified slope. The sealed-end theorem alone gives no such guarantee at a prescribed rational slope. [Sealed-end result](README.md)

### The eight-reflex pair at all lengths

Use the [two-arm chart](l1-minimal-ray.md) with S=(0,2) and T=(0,8). The arms extend from x=1 to x=1+L with apertures (0,4) and (6,10). The chamber reaches x=9+L. For the two direct end legs, A=2+s and B=2−s. Thus c=16s−6 and u=5−8s. Both far-mouth heights lie strictly inside precisely when 1/8 < s < 5/8. The near legs clear their gates throughout this interval.

The remaining winding equation is (L+9)s−3 = 8k. For 0 < L ≤ 7, take k=0. For L > 7, the slopes (3+8k)/(L+9) have spacing strictly below 1/2, the width of the admissible open interval. Hence some integer k works. At the far wall the ray reaches physical height u+8s=5. Its return reaches the upper mouth at physical height 5+8s. All corridor bounces lie on smooth walls because both mouth hits are strict. This proves lighting for every real L > 0, including every lattice length.

The previous direct chord covered L < 15. The added windings cover the entire tail for this pair. The proof leaves open general end placements where the alignment slope hits a corner or the only matched phases land at mouth endpoints. [Previous short-length bound](l1-flat-collapse.md)

### Mirror partners with an arbitrary far chamber

Suppose a horizontal reflection σ exchanges the arms and their near chambers. Cut the room on the symmetry axis and keep the half containing the interior lattice mark S. Assume this half consists of a fixed near chamber A, one straight horizontal arm of width w and length L, and a fixed far chamber D. Sealing the mouths must give strictly simple lattice chambers. Assume the cut has a lattice endpoint E in D on a smooth vertical wall of the full room. In the half-room E is a convex corner. Use coordinates on an adapted lattice grid for these hypotheses.

Then S lights σS whenever

    m = 4 max(area A, area D),    T = 1 + F_(3m−1),    L ≥ 4wT²,

where F₀=0 and F₁=1. The bound works for every interior lattice S in A. The far chamber may have reflex corners.

To see the endpoint extension of d124, launch its backward ray from E through the unique inward quadrant. Choose the corresponding copy on the four-copy unfolding. The launch begins at a lattice vertex of an incident square. D124's Fibonacci portal bound applies to every starting square. It counts only positive horizontal travel. The common slope interval through the first hit excludes all subsequent grid vertices on both end legs. The same phase sweep therefore joins S to E in the half-room, with a transverse arrival and no earlier corner contact. E is used only as an endpoint. [D124 portal proof and threshold](effective-chamber.md)

Unfold each earlier contact with the artificial seam into the full room. The prefix still ends at E because σ fixes E. If its incoming velocity is v, the reflected reverse prefix starts with −Dσ(v). This equals specular reflection of v in the vertical wall at E. The two prefixes therefore form one legal billiard path from S to σS. [Seam-end continuation](l1-seam-parity.md)

This deduction supplies the missing prefix for these mirror partners without prescribing a rational alignment slope. Its threshold depends on the fixed chambers. For two unrelated endpoint marks the reflected reverse prefix ends at σS, so that case remains open.
