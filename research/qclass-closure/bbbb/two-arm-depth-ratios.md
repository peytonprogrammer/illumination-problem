Advances: L1, parallel separating arms. For two unrelated marks in fixed near chambers, only finitely many positive limiting depth ratios can defeat the one-reflection construction when both the arm length and far-chamber depth grow.

### Statement

Use two horizontal arms of equal length L and width w. Both far mouths lie on the left wall of an empty rectangle of height H and depth d. Their disjoint open height intervals are (a,a+w) and (b,b+w), with 0 ≤ a < a+w ≤ b < b+w ≤ H. All transverse dimensions stay fixed. The near chambers are separate, fixed, sealable rooms, each with a specified interior mark. The assembled room must be strictly simple. The [sealed-end theorem](README.md) supplies two regular first-mouth legs on one open interval of positive slope magnitudes.

Suppose L and d both tend to infinity and d/L has a limit. The pair is eventually lit if the limit is zero or infinity. For a finite positive limit ρ, the same holds unless

    2wρ/H = p/q in lowest terms,     p + 2qw/H ≤ 4.

The integers p and q are positive. The listed ratios are exceptions to the guarantee. The proof supplies no dark examples. Its threshold can depend on the fixed near chambers, marks and ratio. The path crosses each arm once and reflects once on the far vertical wall. It can also reflect on the rectangular chamber's floor and roof.

### Match signed phases

Set P=2w and Q=2H. On the common end-leg interval let A(s) and B(s) be the continuous signed phases at the near mouths, measured in the direction of the completed chord. At the far mouths the required arm phases are u=A(s)+Ls and v=B(s)−Ls modulo P. Take their representatives in (−w,0) or (0,w), discarding mouth endpoints. An arm mouth with floor h maps its relative phase z to the rectangular chamber phase

    Φ_h(z) = z + sign(z)h   (mod Q).

Unfolding the floor and roof gives the exact matching equation

    Φ_a(u) + 2ds − Φ_b(v) = 0   (mod Q).

This includes the two velocity signs at each mouth. A corner hit on the far wall would require Φ_a(u)+ds to be a multiple of H. That would return the ray to its starting physical height on the left wall. The two open mouths are disjoint, so a matched path cannot hit a far corner.

### Positive finite limiting ratio

Fix a slope s₀ inside the common interval. First freeze A and B at this slope. As t=Ls runs once around its P-circle, at most four points put A+t or B−t at a mouth endpoint. Some uninterrupted interval has length at least P/4=w/2. On it the residual Φ_a(A+t)+2ρt−Φ_b(B−t) has derivative 2(1+ρ). In successive periods its starting values advance by 2ρP modulo Q.

If 2ρP/Q=p/q, the first q starting values form an equally spaced grid of gap Q/q. A branch sweeps more than one gap whenever

    (1+ρ)w > 2H/q.

Substituting 2wρ/H=p/q gives the claimed inequality p+2qw/H>4. For irrational 2ρP/Q, a finite initial segment of the rotation has maximum circular gap smaller than (1+ρ)w. This follows from density and compactness of the circle. Both gap bounds hold for every initial offset.

Here is why freezing gives a true chord. Trim the chosen branch at both ends while retaining a sweep strictly larger than the grid gap. Reserve a further positive margin inside this sweep. Starting at s₀, write s=s₀+Δ/L. The selected finite number of whole periods and their branches need only bounded Δ, uniformly in the initial phase Ls₀. Keep the actual initial bar phase 2ds₀. Over these periods replacing 2(d/L)Δ by 2ρΔ incurs a uniformly vanishing error. The changes in A and B also tend uniformly to zero. The branch trim keeps the actual phases away from the four cuts. For some branch a multiple of Q therefore remains strictly between its two actual residual values. Continuity gives an exact hit. If d/L tends to infinity, use just one trimmed branch and the actual coefficient 2d/L. Its residual span tends to infinity, so the same endpoint argument works.

### When the arms grow faster than the depth

Suppose d tends to infinity and d/L tends to zero. At a fixed common slope s₀ consider two possible exact alignments. An upward lower phase u in (0,w) transmits to upper phase u if 2ds ≡ b−a modulo Q. It transmits to upper phase u−w if 2ds ≡ −(b+a+w) modulo Q. In the second case the ray exits moving downward. Write κ₀=0 or −w for these two offsets.

At alignment the required root is (A+B−κ₀)/2 modulo w. The two choices differ by w/2. At s₀ one choice therefore lies at least w/4 from the endpoints of (0,w). Choose its nearest alignment slope s*; the distance to s₀ is at most H/(2d). On |s−s*|≤w/(32d), put κ=κ₀+2d(s−s*) and take the nearby representative u=(A+B−κ)/2 modulo w. Continuity and the w/4 margin keep u and u+κ strictly inside the two chosen phase halves for all sufficiently large d.

It remains to solve Ls+A−u ≡ 0 modulo P. Across this interval Ls increases by wL/(16d), which tends to infinity. The other terms stay bounded. The intermediate value theorem gives a solution. This step uses growing d to place an alignment inside an already available end-leg interval.

### Example and scope

For the recorded aperture dimensions w=4 and H=10, the possible exceptional scaled ratios 2wd/(HL) in the limit are 1/3, 1/2, 1, 2 and 3. This list applies to unrelated marks in arbitrary fixed eligible ends. The [earlier two-arm calculation](two-arm-phase-matching.md) instead covers the named pinned pair at fixed d=8 for every L. The present argument does not settle the exceptional ratios, arbitrary fixed depths, or varying near-end geometry.
