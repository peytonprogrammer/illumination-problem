Advances: T10, mask 8052. A uniform first-return neighborhood of the recorded passage collapse. [D269 verdict: SOUND](../../d269-review-threshold-uniformity/review.md).

**Claim.** Scale horizontal distances by the width w of the right chamber and vertical distances by its height R. Use the following dimensionless quantities:

    b=B/w, c=C/w, a=A/w, h=H/R, t=τ/R,
    α=(P−ρ)/(Rb).

Here ρ is the depth of S below the left roof and τ the height of T above the right floor. In the above-shoulder placement suppose

    2.9<b<3.1,   0.2<c<0.3,   0.01<a<0.02,   0<t<0.01,
    |α−1/2| < 1/131072,        0<h<10⁻¹².

Then a ray from S crosses the passage once and reaches T during its first stay in the right rectangle. It avoids the right extension. The result allows arbitrary real dimensions and marks in this neighborhood. The constant is sufficient; no optimality is claimed.

At the recorded limit (b,c,a,α,t)→(3,1/4,2/159,1/2,0). The strict bounds therefore give a relative neighborhood for all valid configurations approaching this point. The upper bound on t includes the limiting value in the relative physical domain. In physical units the new threshold here is H₀=10⁻¹²R. The chart placement already requires H<min(P−ρ,R−τ). There is no constraint on the relative sizes of the source abscissa, the two endpoint depths, or the two passage row heights.

**Normalized-gap radius.** Take η=10⁻¹³ in the [README sup norm](README.md#the-recorded-frontier). Write U=P−ρ and X=4799·17. At the limit, w=4/X, R=2/5 and U=3/5. Within η, B,C,A each change by at most η, w by 2η, R by 4η and U by 3η. These are sums of consecutive refined gaps. Hence w≥4/X−2η and R>0.39. Each of b,c,a differs from its limit by at most 7η/(4/X−2η)<2·10⁻⁸. Also |U/R−3/2|≤9η/R<24η. Thus |α−1/2|≤(24η+10⁻⁸)/2.9<1/131072. The two passage gaps and the floor offset give h≤2η/R<10⁻¹² and t≤η/R<0.01. All valid inputs in this ball satisfy the stated strict bounds.

## What fails in the earlier threshold

For a centered launch λ₀ with wλ₀/R=p/q, put D=B+C, G=1+D/B. For q≥2, qw>4B and 0<C≤2B the [previous proof](first-return-winding.md) gives the following sufficient physical threshold. Include P−ρ and R−τ in each minimum. Here Δ is the distance of z−σAλ₀ to (2R/q)ℤ for the selected axial image sign σ, with z=R−τ.

- Δ=0: take R/(2q).
- 0<Δ≤R/q: take the minimum of R/(2q), Δ/(2G) and BΔ/(16qw). Also include R/q−Δ when Δ<R/q.

Take the largest valid threshold if several image choices apply. An irrational centered ratio supplies no q. Even rational ratios in the same geometric range can have arbitrarily large reduced denominator. The target residue can approach either grid boundary independently. Consequently the ordering of the five gaps does not classify this threshold. [Perpendicular-passage rounding](../../../../../qclass-closure/bbbb/perpendicular-passage-rounding.md) requires matching both a slope and its reciprocal. Here there is one passage and one slope. Independent nearest-integer choices are a risk in both calculations, but the perpendicular-passage parity obstruction does not transfer.

## Shared equations

Use downward height from the passage roof. With source image vₛ=h−bα the gate representatives satisfy

    E=vₛ+b s in (0,2h),     F=E+c s−2hi in (−h,h).

The reflected source image 2h−vₛ permits replacing α by −α. Write D=b+c. Choose a reference slope s₀ and put e=s−s₀, f=h+b(s₀−α)+c s₀, so F=f+De−2hi. At horizontal travel u in the right rectangle, its developed height is us₀+F+ue. The target images occur at u=2J±a and signed height ±(1−t) modulo two. A contact with a side at travel j has height js₀+F+je. Both openings are within distance h of even integers. Odd integer heights are solid floor corners. At either convex-corner truncation, point reflection about the unfolded corner maps the target image at u to another image on the line at 2j−u. The two images fold to the same physical target because the two perpendicular wall reflections compose to that point reflection.

The change from the fixed-data proof is the order of rounding. Once an image class supplies a travel u and signed residual d, impose F+ue=d. Round i nearest to (f+Dd/u)/(2h), and put e=(d−f+2hi)/(D+u). Then

    |e−d/u| ≤ h/(D+u),          |F| ≤ hu/(D+u) < h.             (1)

This makes the target exact and clears the right entrance. The remaining checks concern the left gate, earlier contact heights, and the choice of reference.

## Large denominator, with a possibly detuned entrance

Assume s₀=p/q in lowest terms, p odd, q>64b, h<1/(64q) and |b(s₀−α)|≤h/8. Put κ=1/q. Choose a target image Z and axial sign σ so that Z−σa s₀ has nearest signed residue Δ∈[0,κ] modulo 2κ. Negating Z and σ together permits this sign choice. At the tie Δ=κ, choose +κ explicitly: +κ and −κ represent the same residue modulo 2κ. Solve Z−us₀≡Δ modulo two. Since p is invertible modulo q, the eligible u form one progression of step 2q with u=2J+σa.

**Small target residue, Δ≤16h.** The opposite travel and target signs permit residual −Δ. Take the longer of the two representatives u and −u modulo 2q, with the corresponding signed d. Thus q<u<2q, since a is strictly between zero and one. By (1), |e|≤17h/q. Consequently |b(s−α)|<h and the first gate clears. Throughout the rectangle the residual F+je lies between F and d, of magnitude at most 16h. The only side contact centered on an integer is j=q. All other centers are at least κ from any integer. At j=q the center is the floor, since p is odd. If the ray hits that convex corner exactly, its formal continuation retraces the incoming segment. The earlier target at travel 2q−u>0 gives the legal truncated path. There is no earlier mouth hit.

**Large target residue, Δ>16h.** If Δ≤κ−h, keep this travel class and set d=Δ. Otherwise there is one dangerous roof residue j₀ with j₀p≡−1 modulo 2q. In addition to u, the class 2j₀−u with opposite target and axial signs permits residual 2κ−Δ. This follows by negating the endpoint congruence and using 2j₀s₀≡−2κ modulo two. The two distances from the preceding dangerous roof contact add to 2q. Choose the class with distance at least q. Set d to its residual. In both cases 16h<d<κ+h.

Put K=d/h. Choose the first member of that travel progression strictly above 2b(K+1). It lies below q(K−1)/2: the interval length exceeds q(15K−17)/32>2q. Formula (1) now gives

    2h/q < e < h/(2b).

Both gates clear. The residual at side contacts increases from F to d. It exceeds h at j≥q. Centers divisible by κ but outside the nearest grid positions to a roof or floor give ordinary wall hits. More explicitly, a center equal to a roof or floor requires q dividing j, where the residual exceeds h and stays below κ+h. Centers at least 2κ from every integer stay more than h away. At centers one step above an integer the residual stays above −h and below κ+h, so no such contact hits a corner or opening (q>64b). At centers one step below an integer, the case d≤κ−h is safe since the residual is strictly below d before the target.

In the other case a roof one step above the center is safe because d−(F+je)≥qe>2h at the preceding dangerous residue and at all its predecessors. A floor one step above the center could be hit exactly once, when F+je=κ. This can occur only for d>κ. Its remaining travel satisfies

    (u−j)/u = (d−κ)/(d−F) < h/(κ−h) < 1/2.

The formal continuation at this convex corner retraces to a target already reached at positive travel 2j−u. Truncate there. This covers the exact grid boundaries as well as arbitrarily close offsets.

## The half-period reference

Suppose |α−1/2|≤256h. By reflecting the source image when necessary, take s₀=±1/2 and the corresponding signed launch center with e_c=α_signed−s₀≥0. Write e=e_c+hv/b for 0<v<1, so E=h(1+v). Choose u=2J−sign(s₀)a with J odd and Z=1+t. Its residual is d=t+a/2, with 1/200<d<1/8. This progression has step four.

A subinterval of v of length 1/64 satisfies F+4e>h on one regular branch. Indeed F/h is a sawtooth of slope D/b between −1 and 1, with at most one seam on (0,1). Consider F/h+4v/b−1, which is a lower bound for (F+4e−h)/h. If a seam occurs at v₀≥1/8, its left limit is at least 5/32. If the seam occurs earlier, the limit at one is at least −2+9/4−(6/5)/8=1/10. With no interior seam the endpoint bound is at least −2+9/4. These estimates use D/b≤6/5, D/b≥1 and 4/b≥5/4. The slope is less than three, so the last 1/64 before the selected limit works.

On that subinterval write F=f₁+De. Then |f₁|<1100h, 0<e<257h. Solving F+ue=d gives an open travel interval of length greater than d/(512·257²h)>8, with lower endpoint greater than four. Indeed d−f₁>d/2 and the e-interval has length h/(64b). Choose two consecutive members of the travel progression. Their endpoint slopes are distinct. At most one makes F+2e=0, so choose the other. The odd side contacts have centers at half-integers. Their residuals stay between −h and d<1/8. At contact two the center is the floor and the residual is nonzero. From contact four onward the increasing residual exceeds h. All side contacts therefore clear openings and corners.

## Choosing the reference for every real input

Put N=⌊1/(256h)⌋≥1/(512h). Dirichlet's elementary pigeonhole argument gives a reduced p/q with 1≤q≤N and |α−p/q|≤1/(qN). To implement this choice, take the last convergent of α of denominator at most N, or α itself if its reduced denominator is at most N. The next convergent, if needed, bounds the approximation error.

If p/q=1/2, then |α−1/2|≤256h and the half-period proof applies. Otherwise q>32768: the distance of p/q from 1/2 is at least 1/(2q), while N>4 and |α−1/2|<1/131072. If p is odd, keep p/q. If p is even, choose N<q′≤2N such that pq′≡1 modulo q and put p′=(pq′−1)/q. The determinant is one and p′ is odd because q is odd. This changes the approximating slope by 1/(qq′). The final reference s₀ therefore satisfies

    |s₀−α| ≤ 2/(qN) ≤ 1024h/q < h/32.

Its denominator is greater than 64b and at most 2N≤1/(128h). Since b<4, the large-denominator hypotheses all hold. This proves the uniform claim. The construction uses integer arithmetic and rounding, without a sweep over rooms or rays.

## Scope of the result

This covers every relative ordering, including different scales, of the five vanishing refined gaps at the specified limit. The finite split uses the entrance approximation and the target residue. No split by a geometric rate is necessary. The proof is independent of the relative thicknesses of the two rows making up the passage.

This neighborhood and [K(12)](README.md) do not exhaust the 8052 parameter space. For instance, a mark can approach an outer wall with H/R bounded away from zero. Such configurations leave K(12) and stay outside this neighborhood. Other arguments may cover parts of that complement. A coverage proof for every remaining face and the intervening interior, or an explicit cover by already proved regions, is still needed for mask closure.

**Post-review edit.** Added the normalized-gap radius and the point-reflection explanation, renamed the source image and grid spacing, and specified the residue tie. D269 reviewed snapshot `bce918abbed0`.
