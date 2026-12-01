Advances: T10, mask 8052. A rational entrance direction gives an explicit target hit before the passage reopens, for sufficiently small passage height at fixed terminal data. Unreviewed.

The [endpoint-offset obstruction](endpoint-offsets.md) allows the passage height H to shrink after the marks have been chosen. In that order the obstruction to bounded terminal travel has a constructive solution. The required thickness depends on the marks and on an arithmetic period.

## Fixed terminal data

Use downward coordinates from the passage roof. Keep the horizontal geometry, terminal heights P,R, source depth ρ below its roof and target height τ above its floor fixed. The target has downward coordinate z=R−τ. As in the [compact proof](README.md), B is the source-to-mouth distance, C the passage length, w the right width, and A the target depth inside that width. Assume 0<A<w, 0<C≤2B, 0<ρ<P and 0<τ<R. Require H<min(P−ρ,R−τ) for the specified chart placement.

Choose either source image v=H−P±ρ, and let λ₀=(H−v)/B. These choices are independent of H after subtraction. Suppose wλ₀/R=p/q in lowest terms, p,q positive, q≥2 and qw>4B. Then every sufficiently small H lights the pair with a **single passage crossing**. The ray stays in the right rectangle until it reaches T. The right extension may occupy any permitted fraction of the far side aperture.

For explicit choices, put D=B+C and G=1+D/B. Choose a sign for the axial target image, for example σ=1. Reduce z−σAλ₀ to its nearest residue modulo 2R/q. Negate z and σ together if necessary. The resulting distance Δ lies in [0,R/q]. Writing Z=±z, solve

    Z−uλ₀ ≡ Δ  (mod 2R),       u=2wJ+σA.

This is one linear congruence for J modulo q, solvable since gcd(p,q)=1. The permitted positive travels form a progression of step 2qw.

### Positive distance

For 0<Δ≤R/q use

    H < min{R/(2q), Δ/(2G), BΔ/(16qw)}.

When Δ<R/q also require H<R/q−Δ. If Δ=R/q, apply the image choice below before selecting a travel.

Put λ=λ₀+e with H/(2B)<e<H/B. The first gate representative E=v+Bλ=H+Be lies strictly inside (0,2H). At the right entrance take F=E+Cλ modulo 2H in (−H,H), excluding the seams. On each branch F=f+De. The e-window has length H/(2B), less than the seam spacing 2H/D. A regular piece (a,b) therefore has length at least H/(4B). Choose the longer piece when a seam occurs. Throughout this piece |f|≤GH.

For a candidate terminal travel u, impose F+ue=Δ. The eligible u-interval is

    ((Δ−f)/b−D, (Δ−f)/a−D).

Its lower endpoint exceeds 8qw−D>0. Its length exceeds BΔ/(8H)>2qw. Take the first member of the chosen progression strictly above the lower endpoint. Set e=(Δ−f)/(D+u). This gives the exact target image.

At the i-th side contact before T, horizontal travel is iw and the developed ordinate is ipR/q+hᵢ, where hᵢ=F+iw e. The residual increases from F>−H to Δ and stays strictly below Δ at every earlier contact. At i≥q it exceeds H because qw e>2H. A center at a roof or floor level requires q dividing i, so at such contacts the residual clears the opening and corner. For the other centers, if Δ<R/q−H, the contact stays strictly more than H from every multiple of R. Thus both the near mouth and the extension mouth remain clear. Roof and floor contacts between sides are regular.

### Target on a grid boundary

If Δ=R/q, an earlier floor corner still cannot occur: the residual stays strictly below R/q and exceeds H at every center divisible by R. The additional opening risk occurs only when ip≡−1 modulo 2q. If p is even, that congruence has no solution. If p is odd, let i₀ be its unique solution modulo 2q. Besides u the opposite target image permits

    u′ ≡ 2i₀w−u  (mod 2qw).

Indeed negating Z and substituting u′ leaves the residue −Δ+2R/q=Δ. Both travels have the required form with opposite axial signs. Their distances from the preceding i₀w modulo 2qw add to 2qw. Neither distance is zero because the target lies strictly inside the column. Choose the travel class with distance at least qw. At every earlier contact in the dangerous residue, Δ−hᵢ≥qw e>2H. The other contacts obey the preceding clearance argument; approaching a floor within H is legal provided the contact misses the corner. This proves first-return avoidance also at equality.

If Δ=0, take the shorter positive travel of u and −u modulo 2qw, reversing the target signs as needed. Then 0<u≤qw. Choose i nearest (H+Cλ₀)/(2H) and set

    e=(2Hi−H−Cλ₀)/(D+u).

Now |e|≤H/(D+u), so E lies in (0,2H), F=−ue lies in (−H,H), and the target matches. Every earlier contact has index below q. Its center has distance at least R/q from every multiple of R, and its residual has magnitude at most H. Thus H<R/(2q) suffices, including when e=0.

## What this proves at the recorded face

At the [recorded limit](README.md#the-recorded-frontier), B/w tends to three. Both w(P±ρ)/(BR) tend to 1/2. Since ρ>0 they cannot both equal 1/2. Sufficiently near that limit, B/w<5 and both ratios differ from 1/2 by less than 1/40. A rational nonhalf ratio in this interval has denominator q>20, since |p/q−1/2|≥1/(2q). Thus rational terminal data in this neighborhood supply the required q, and C≤2B there as well. For each such fixed choice the displayed threshold is positive, even for either grid-boundary coincidence. The split d/e of the passage height can vary arbitrarily.

Consequently the previous finite-list exclusion and this theorem can hold in the **same rooms**. After choosing the rational marks, take H below both thresholds. A path then hits T during its first stay in the right rectangle, while its terminal side travel exceeds any previously prescribed finite list covering all shorter choices. No passage recrossing is necessary in these examples.

The quantifiers matter. The denominator q can grow as the marks move, and the positive target residue can approach either grid boundary. The estimate gives no uniform thickness for independently moving data. Irrational entrance directions also need a separate argument unless another lighting test applies. Mask 8052 remains open.

**Exact check.** On the recorded m=1000 terminal geometry, the [arithmetic replay](check_first_return.py) sets H to half the sufficient threshold. It verifies the two gates, the folded endpoint, and all intervening side contacts by residue class. The original mark offsets give 38,415,138 earlier side contacts. Target offsets prescribed on the same rectangles test Δ=0 and Δ=R/q, with 15,102 and 38,415,138 earlier contacts. These are constructed path lengths. No directions or rooms were scanned.
