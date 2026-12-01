Advances: T10, returning paths in mask 8052 and stacked halls.

**Prediction.** The two terminal phases can match on 8052, but the opposite vertical directions of its outward legs require a different passage crossing from 6623's floor bounce.

## Terminal-return lemma

Cut at two vertical mouths. Suppose a regular billiard segment crosses the intervening passage from one mouth to the other. Require both mouth points to be in the relative interiors. Extend the segment backwards into the left terminal and forwards into the right one. During each extension suppose the vertical velocity keeps its sign up to the mark. Terminal side walls may reflect the horizontal velocity any number of times.

For either terminal let W be its width, E its entry height, Y the height of the mark, and A its inward horizontal distance from the mouth wall, with 0<A<W. Measure horizontal travel away from the mouth, including after each reflection. Write p>0 for the magnitude of vertical travel per unit horizontal travel and σ for the outward leg's vertical sign. The exact test for this terminal is:

1. The positive travel U satisfies `Y=E+σpU` and `U ≡ ±A (mod 2W)`.
2. Between E and Y the leg stays within the terminal's open vertical range. At each earlier travel `kW<U`, k=1,2,…, the point `E+σpkW` belongs to a smooth solid part of the far wall for odd k, or the mouth wall for even k.

Apply this test at both ends using the velocities inherited from the same passage segment. Unfolding the vertical side reflections sends each terminal to a strip. The horizontal images of the mark have exactly the two residues in condition 1. The only possible exits or corner contacts before arrival occur at the side events in condition 2. Folding the strips back gives the required chord. Conversely these conditions follow from any chord of this form. Terminal roof or floor bounces are outside this version. No common floor, centered marks or integral rises are necessary. Integer rises supplied one way to preserve the residues in 6623.

For a mouth or appendage below a rising leg's escape height, testing its first wall visit suffices: subsequent visits rise by 2Wp. The downward version holds with the inequalities reversed. Omit a wall test if the mark occurs before the first visit. This is what makes the criterion independent of the number of terminal windings below.

## Mask 8052: opposite outward signs

Measure height upward from the passage floor. The three principal columns are [0,P], [0,H], and [−q,H] in height, from left to right. The fourth column opens in the right far wall over (d,H), with 0<d<H. Write l,C,w for the first three widths. Let B,A be the distances of S,T from their respective mouths, and z,−β their heights. The three residual placements have d<z<H, z=H, or H<z<P, and 0<β<q.

Take a rightward passage segment that enters and exits with descending vertical velocity. Its outward left leg rises; its outward right leg descends. Choose positive terminal travels and a number of full vertical periods in the connector:

    U ∈ 2lℤ ± B,     V ∈ 2wℤ ± A,     j ∈ ℤ, j ≥ 0,
    p = (z+β+2Hj)/(U+C+V),
    e = z−Up,        f = Vp−β.

The gate test is `0<e,f<H`. Indeed `e−Cp=f−2Hj`, so folding the middle segment matches both position and vertical velocity. Its roof and floor hits occur strictly between its ends. The only additional tests are:

| Wall | When reached before the mark | First contact must satisfy |
|---|---|---|
| Left mouth wall | U>2l | e+2lp>H |
| Right far wall, with appendage | V>w | f−wp<d |
| Right mouth wall | V>2w | f−2wp<0 |

The remaining left side is solid. All side-contact heights are strictly between the terminal caps because the leg terminates at the interior mark. Later visits move farther into the solid part of each wall. This gives exact eligibility for these strict-entry, even-passage-crossing branches. Missing the test leaves open other passage branches and terminal cap reflections. [8052 geometry and far-wall opening](orthoconvex-8052-wall-return.md)

### Rounding without a depth or width cutoff

Take U=B and j=0, and write D=B+C. Let V be the **first** member of `2wℤ ± A` strictly above `V₀=βD/z`. Adjacent members are at most `2 max(A,w−A)<2w` apart. The constructed slope and exit height satisfy

    p = (z+β)/(D+V),       f/p = z(V−V₀)/(z+β),       e = f+Cp = z−Bp.

Whenever `β≥z`, this puts `0<f<wp`. The ray clears the appendage at its first far-wall hit and clears the mouth wall on return. The left mark precedes every left side event. If `z≤H`, then `0<f<e<H`, including z=H. Thus **all below-shoulder and equal-shoulder placements with β≥z are lit, at arbitrary widths and passage height**. On a pinching sequence with β bounded away from zero and H tending to zero, those two placements eventually satisfy the theorem. For above-shoulder placements the same proof works whenever the computed e<H and f<wp. For all placements the three-row table can succeed beyond these convenient inequalities.

The earlier vertical comparison already covers this entire β≥z region: its travel t≥β≥z=α+K makes its width inequality strict because 0<A<w. This gives a returning-path proof of that region. The paired-winding result below is the separate extension. [Earlier comparisons](orthoconvex-8052-short-winding.md)

### A uniform paired-winding lemma

Fix the horizontal geometry and the passage height H. Take positive integers g,h, admissible starting travels U₀,V₀, and use

    U = U₀+2lg i,   V = V₀+2wh i,   r = lg/(wh),   Δ = U₀−rV₀,
    D₀ = C+U₀+V₀,   J = 2lg+2wh.

This keeps U−rV=Δ for every i. Choose a positive middle winding j, set p₀=2Hj/C, and write N=z+β+2Hj. Round i nearest to (N/p₀−D₀)/J. Require i≥0 and N/p₀>J/2. Then

    |p−p₀| ≤ η = p₀ J / [2(N/p₀−J/2)].

Set E₀=(z−rβ−p₀Δ)/(1+r). At p=p₀ both mouth heights would equal E₀. At the rounded p they satisfy exactly

    e = E₀ + (rC−Δ)(p−p₀)/(1+r),
    f = E₀ − (C+Δ)(p−p₀)/(1+r).

These follow by solving e−f=C(p−p₀) and e+rf=z−rβ−Δp. Thus it suffices to check the strict gate and wall inequalities at the **two endpoints** p₀±η, using the displayed affine e and f and p₀−η>0. This produces one legal winding pair without testing individual returns.

In particular, if z−rβ is fixed and z+β grows, η tends to zero. A reference height E₀ strictly inside both gates, with strict reference wall clearances, certifies the whole tail. The same conclusion holds uniformly when E₀ ranges over a closed interval with a positive margin in all the inequalities. Terminal caps can vary arbitrarily as long as both marks remain interior. This is a sufficient arithmetic family across terminal dimensions; it makes no assertion for unmatched ratios.

### Above the shoulder: paired windings on the recorded frontier

Use the exact frontier for real m≥1000 and ε=1/100. In the preceding coordinates it has

    l=12, C=1, w=4, H=4, d=1/1200, z=12m, β=8m−2ε,
    P=12m+ε, R=q+H=8m+4−ε, B=8P/R, A=12R/(159P).

Take j=1 and round a single integer:

    i = nearest integer to (((z+β+8)/8)−(B+9+A))/40,
    U = 24i+B,     V = 16i+8+A.

Either tie works. The denominator U+1+V differs from (z+β+8)/8 by at most 20. It exceeds 2480, with i positive, so |p−8|<0.065. The exact parameter formulas give 11.994<B<12 and 0.05<A<0.0505. Consequently `−0.082 < U−3V/2 = B−12−3A/2 < −0.075`. The two height equations reduce to

    e−f = p−8,        e+3f/2 = 3ε − p(U−3V/2).

The right side of the second equation is between 0.625 and 0.692. Solving the two linear equations puts both gates strictly between 0.20 and 0.32. The return tests follow since p>7.93, 2l=24 and w=4. The terminal windings grow with m, but these margins hold for every m≥1000. This is a second certificate for the exact frontier; the earlier horizontal identity already lights that sequence. D269 separately covers its sufficiently thin neighborhood. The present bound does not establish a neighborhood under arbitrary motion of the horizontal gaps and vertical offsets. [Frontier and earlier identity](8052-compact/README.md#the-recorded-frontier) · [D269](../d269-review-threshold-uniformity/review.md)

## Stacked hall: freely placed floor bounce

For two terminal columns on a common floor, use coordinates x=0 and x=C for the two mouths. Take any sequence of rectangular intervening columns over [0,C], with floor zero and positive roofs hᵢ. The terminal widths l,w and inward mark distances B,A may be unequal and off-center. Let a,b be the mark heights. Choose positive `U ∈ 2lℤ ± B` and `V ∈ 2wℤ ± A`, and put

    p = (a+b)/(U+C+V),       ξ = a/p−U.

When 0<ξ<C the candidate passage graph is `y=p|x−ξ|`. Require its value at both ends of every intervening column to be strictly less than that column's roof. This endpoint check controls its full extent. The fold at ξ is on the smooth floor, including when ξ is on a column seam. The terminal entries are `pξ` and `p(C−ξ)`. For a solid far wall and an opening from the floor to a lip of height h, require entry+2Wp>h if the first mouth-wall return precedes the mark. These are exact conditions for this one-floor-bounce passage with terminal side reflections and strict roof clearance. More general side openings use the terminal lemma.

In d169's named 6623 room of x-gaps (5,2,1,3) and y-gaps (1,5,2,1), use S=(3,7) and T=(9,7). The physical mouths are at x=5 and 8. Take U=8, V=7, C=3, giving p=7/9 and ξ=1 (physical x=6). The left low column has entry and exit heights 7/9, both below 1. The right low column reaches 14/9, below 6. The first left and right mouth-wall return heights are 77/9 and 56/9, respectively; the former occurs after S, and the latter clears the right lip at 6. Both marks are off-center. The same certificate extends when the terminal roofs rise above the marks and preserve the mask. [D169 named geometry](../d169-review-d15r3/checks.log)

The paired-winding choice also applies directly here. Keep the same U,V,r,Δ,J,D₀. Prescribe any reference slope p₀>0 and round i nearest to (((a+b)/p₀)−D₀)/J. With N=a+b the same η bounds |p−p₀|. Instead of the 8052 equations the entrance heights now satisfy

    e+f=Cp,     e−rf=a−rb−Δp.

For fixed a−rb these again make e and f affine in p. The clearance at a passage endpoint x above the floor, measured from the left mouth, is equivalent to |px−e| below the adjacent roof heights. Accordingly all gate and wall inequalities can again be checked at p₀±η. If the two reference entries are positive, the pivot lies strictly between the mouths; impose the same positivity at the two interval endpoints. This gives the same tail construction for arbitrary l,w whenever the displayed reference margins hold.

## Residual and verification

For arbitrary 8052 dimensions, the residual of this branch consists exactly of placements where **every** eligible (U,V,j) fails a strict gate or an applicable wall row. The explicit unconditional region above removes β≥z for d<z≤H. Its complement in those two placements is β<z, subject to the full test and all earlier certificates. Above the shoulder, the open implication is choosing terminal residues that keep both e and f inside (0,H) while satisfying the three wall rows. The ratio 3/2 cancels the growing part on the named frontier; free ratios have no such guarantee here.

For a general common-floor stack the remaining arithmetic condition is to select U,V so that the computed bounce point lies inside the passage, the graph clears all roofs, and both applicable returns clear their lips. The lemma neither closes a full word nor gives an example missing every returning path.

Four prescribed physical replays used d57's exact wall tracer. In the d263 m=2 room, below- and equal-shoulder placements reached T with 3 and 1 reflections. The above-shoulder frontier at m=1000 reached T with 376 reflections (i=62). The unequal-width 6623 example reached T with 4 reflections. Only the stated rays were replayed. Run `python3 -B check_terminal_return.py`. [Replay script](check_terminal_return.py)
