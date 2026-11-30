Advances: T10, mask 8052, real-gap winding selection. Partial result, unreviewed.

There is a closed-form choice of right winding count across a range of shorter widths. It gives a sufficient condition covering every width at fixed entrance data. An independent vertical comparison covers another region and discharges the entire previous long-winding example. Neither comparison proves mask 8052 closed.

## Right excursion with a power-of-two winding count

Use downward coordinates from the middle roof, as in the [width theorem](orthoconvex-8052-wide-right.md). The middle column has width C and height H. The source is B horizontal units before the middle column. Set D=B+C. The right rectangle has width w, height R>H, and target (A,z) relative to its entrance, with 0<A<w and H<z<R. Both side openings lie in downward heights [0,H]. An open entrance branch a<λ<b has signed entry F=f+Dλ in (−H,H). It can include a smooth shared-wall contact.

Put Δ=b−a and M=max(H,|Aa−z|,|Ab−z|). Assume R>H+M. Take J to be the largest power of two strictly below R/(H+M). This includes J=1. The test is

    (D+2wJ−A)Δ > 4R.                                            (1)

Choose an odd n strictly inside the interval with endpoints (f+z+(D+2wJ−A)s)/(2R), for s=a,b. Its length exceeds two. Set λ=(2Rn−z−f)/(D+2wJ−A). The target then lies at travel 2wJ−A, on the return leg from the Jth far-wall contact.

At an earlier wall contact, travel is iw with 1≤i≤2J−1. The developed height is

    iRn/J + (1−i/(2J))F + (i/(2J))(Aλ−z).

The error from iRn/J has magnitude at most M. For i≠J, coprimality of odd n and the power of two J places the center at least R/J from every multiple of R. The contact therefore clears the openings and corners by the strict inequality R/J>H+M. For i=J the center is an odd multiple of R. This contact also clears the opening. It hits the floor corner only if F+Aλ=z. In that event the same entrance ray already reaches T at travel A, before the far wall. This gives an explicit winding or a direct hit. In particular wΔ>8(H+M) suffices for (1), since J≥R/(2(H+M)) and 2wJ−A>wJ.

## The shorter-width partner

Choose a positive entrance branch with a>max(2H/A,H/D). Then f<0. Such a branch always exists: translate a source image by sufficiently many negative double chamber heights, use the first-gate window, and split at the middle seams. The construction does not require w. Choose a finite open subinterval if needed.

Let Z=2R−z. If (Z−f)Δ/(ab)>4w, the interval ((Z−f)/b−D,(Z−f)/a−D) contains two consecutive distances u=A+2wJ. Its lower endpoint is positive because F(b)≤H<Z. Thus J≥0. For each distance set λ=(Z−f)/(u+D). The first side contact, if needed, has height F+wλ>H. Later contact heights increase up to Z<2R−H. Their physical heights clear both openings except possibly at the floor corner R. The floor crossing occurs at travel (R−f)(u+D)/(Z−f)−D. The two choices shift that travel strictly between w and 2w, since f<0<z<R. Both cannot hit a corner. This is the two-image argument of the [terminal collar proof](../../../../qclass-closure/bbbb/l1-wide-insertion.md), here including the opening on the far wall.

Combining with (1) gives an all-width statement: R>H+M and (2R−z−f)Δ²>32ab(H+M) suffice for every w>A. At fixed source geometry, A and z, these inequalities hold for every sufficiently large R, uniformly even if w varies with R. The formulas do not assume commensurate lengths.

## Vertical comparison with free horizontal gaps

In the [8052 vertical frame](orthoconvex-8052.md), write l=x₁, x₂=l+C, x₃=x₂+w, s=x_S, x_T=x₂+A, q=y₁−y₀, and β=y₁−y_T. Put u=min(y_S,y₃), K=u−y₁, α=y_S−u and t=2q−β. The floor image gives lower-terminal travel t. One can also use β. All these statements concern the specified placements with y_S>y₂.

For horizontal displacement per unit descent p, let E(p) be the signed representative of s+αp modulo 2l in [−l,l). If α=0, E=s. The quantity X=E+Kp has positive derivative between downward jumps. Restrict attention to a passage of X through (x₂,x₃): use its first upward passage to x₃ and the last passage from x₂ before that. Equivalently, work first with levels x₂+ε and x₃−ε and let ε decrease. Both passages occur in a bounded p interval since |E|≤l. On the intervening pieces, E and X give a legal middle line. Its interface lies between them in (−x₃,x₃). It never needs a reflection at the missing wall above y₂.

The p span of this passage is at least w/(α+K) in the limit, because downward jumps only increase the required travel. The target ordinate in the development is X+tp. It has only downward jumps, so it attains every strictly intermediate value between its initial and final limits on regular pieces. To see this, take the first rise strictly above the prescribed value. A downward jump cannot accomplish this rise, even if a one-sided limit equals the value. There are only finitely many jumps on the interval. Excluding exact gate endpoints is harmless under the strict test below.

Target images have largest gap 2max(A,w−A). Thus a legal chord exists whenever

    w(1+t/(α+K)) > 2max(A,w−A).                                (2)

The floor image represents one reflection at y₀. If the unfolded ray hits a bottom convex corner, it retraces its incoming path to T before leaving the bottom strip. Truncating at the earlier visit gives a corner-free chord. If using t=β, no floor contact is needed. Formula (2) in particular holds if t≥α+K, or whenever A=w/2. It also lights every member of the [previous long-winding family](orthoconvex-8052-wide-right.md) at every w>A with its other parameters fixed: in its vertical units t=2(R−2)−(8A−2)>12=α+K. The earlier lower bound concerns a right-terminal excursion only.

## Complementary vertical comparison for deep bottom chambers

Shoot upward, measuring horizontal coordinates leftward from x₃. Write f₀=x₃−x_T. At the lower gate take f=f₀+tp−2wj in (0,w) for an integer j. At the upper gate require E=f+Kp in (x₃−l,x₃+l). The intervening interface is a convex combination of f and E in (0,2x₃). Both hub strips therefore agree on its position and velocity.

For fixed j, E sweeps an interval of length L=w(1+K/t). Its centers form a progression of spacing s₀=2wK/t. Choose the center nearest x₃. Its intersection with the upper window has length at least

    g=max(0,min(2l,L,l+(L−s₀)/2)).

This follows from the overlap of two intervals whose centers differ by at most s₀/2. The final developed abscissa E+αp sweeps a length at least g(1+α/(t+K)). A target image exists if this exceeds 2max(x_S,l−x_S). The calculation also works when α=0. If y_S≥y₃ one can instead use the upper roof image with travel 2(y₄−y₃)−α. A convex-corner roof hit retraces a segment containing the target. A convex-corner hit on the initial lower-floor detour returns to the source, so discard the prefix up to that return.

In particular **w≥l and t≥3K suffice at every size**. If t≥α+K, apply (2). Otherwise α>t−K. Each term in the minimum defining g is at least l(1+K/t) under these hypotheses. The final span is greater than 2l. This argument does not need a width, height, or winding search.

## Margins for a fixed return itinerary

For use with [d262](../d262-proof-generator/gen.py), fix the source image v, middle index i, target sign and image Z, and terminal travel u=2wJ±A>0. Write f=v−2Hi, N=Z−f and M₀=D+u. The slope is N/M₀. The gate margins are the two strict endpoint tests on vM₀+BN against (0,2HM₀) and fM₀+DN against (−HM₀,HM₀). At a side contact tw<u, test fM₀+(D+tw)N between M₀ times the endpoints of the chosen legal wall interval. For a folded legal window (c,R), these intervals are (2Rm+c,2Rm+R) and (2Rm−R,2Rm−c). Use c=h at odd t and c=H at even t. With integer choices fixed, every margin is bilinear in horizontal and vertical gaps. This excludes all wall endpoints, including floor corners. The direct-hit exception in (1) is a separate witness.

## Certificate for the previous stress test

For the integer k≥3 short-room family in the width note, one fixed vertical witness already suffices. Its developed horizontal slope per unit descent is (96k+22)/(96k+20). The upper gate representative is 1+20(p−1), the intermediate representative adds 3p, and the lower adds another p. The lower target image uses five periods. The [d262 check](check_8052_short_winding.py) uses witness S5,S0,H0,D5 and allows independent axis scalings. It even leaves the last horizontal extension and both unused vertical gaps free. Both Z3 and cvc5 return UNSAT for a miss. [LRA certificate](8052-short-winding-vertical.smt2)

Run the checker with the workspace solver environment:

    /tmp/illum-smt/bin/python check_8052_short_winding.py

## Why independent winding estimates leave an unbounded region

Take m≥100 and the following real gaps and marks. Multiplying each axis by a suitable integer also gives lattice examples when m is rational.

    x=(0,10,12,16,48),      x_S=1,          x_T=12+1/4,
    y₁=10m−4, y₀=0, y₂=y₁+1, y₃=10m, y₄=y₁+15m,
    y_S=y₁+14m,             y_T=9m/10.

Here H=K=4, d=1, e=3, l=10, w=4, A=1/4, B=9, C=2. The bottom travels are β=9.1m−4 and t=10.9m−4. The upper travel is α=14m−4. The centering ratio is 1 and the earlier worst-case vertical gate test fails (20<27). Even the larger bottom travel makes the left side of (2) less than 4(1+10.9/14)<7.5. In reverse, g≤4(1+4/β). Even the upper roof image gives final span at this guaranteed overlap below 12, against an upper target gap of 18. This compares lower estimates only; an actual branch may be wider.

The right entrance window has width 8/9 and centers λ₀=(±14+30j)m/9 over all source images. For either target sign, the distance of Aλ₀ from its target residue modulo 2R is at least 58m/180. Indeed after multiplication by 180/m the residue has the form ±70+150j±1638 modulo 3600. Thus M on any branch is at least 58m/180−1/9. The powers of two in (1) remain bounded while the required span 4R=40m grows. The smallest positive branch speed also grows linearly in m. For an unshifted positive branch, the eligible short-width interval has length at most (2R+H+Db)Δ/a², which tends uniformly to zero. The earlier one-reflection width threshold also fails here. In the other direction the slope centers are 4(±9.1+20j)m and the allowable half-width is 16. The smallest positive speed grows linearly, and B times that speed already exceeds the entire left height for large m. The unshifted depth and dyadic sufficient bounds do not settle this regime at either end.

There is a geometric reason a finite list cannot finish this example. For any connecting ray put s=|vertical velocity / horizontal velocity|>0. Before first leaving the upper cap the ray descends α and travels at least α/s horizontally within width l. That costs at least α/(ls)−1 horizontal reversals. To reach T it must make a complete crossing of the middle column of width C and height H. That costs at least Cs/H−1 vertical reversals. The larger bound is at least sqrt(αC/(lH))−1, which diverges even with all horizontal room gaps fixed. For a direct-entry horizontal excursion the middle winding itself grows: reaching the first gate forces s≥α/B from S or s≥β/A from T. For a vertical one-pass chord the first terminal winding grows because the middle levels must carry horizontal displacement at least C during vertical travel K.

This ray lies outside the independent estimates. The coupled rule below does light it. The reflection lower bound explains why a finite list of fully specified paths cannot give that result.


## Coupled upper and lower winding

Here is a separate constructive rule for real gaps, including two deep ends. Use the inner vertical window |E|<l, x₂<F<x₃. Fix signed terminal representatives s and b: one can take s=x_S and b=x_T. Also allowed are −x_S and the image 2x₃−x_T. Write a for the upper vertical travel and t for the lower, with the floor and roof options already stated. Put L=a+K+t. The candidate with terminal integers j,k has

    p=(b−s+2lj+2wk)/L,    E=s+ap−2lj,    F=E+Kp.

It hits exactly the bottom image b+2wk after the remaining travel t. To select j,k, let h be a nearest integer to lt/[w(a+K)]. Increasing j by one and k by h changes (E,F) by g. Increasing k alone gives b₁:

    g_F=2(hw(a+K)−lt)/L,       g_E=g_F−2K(l+hw)/L,
    b₁=(2wa/L,2w(a+K)/L),      |det(g,b₁)|=4lwK/L.

A sufficient rule is |g_F|<w and |g_E|+4lwK/(L|g_F|)<2l, with g_F nonzero. On the line through the base point parallel to g, evaluate E at F=x₂+w/2. Translating that line by b₁ increments this intercept by b₁_E−g_E b₁_F/g_F. Round the translate index n to put its intercept nearest zero. On the selected line round j to put F nearest x₂+w/2. The two rounding errors are at most half a step each. They fit the two strict windows by the displayed inequalities. Set k=hj+n. Exchanging the roles of the two coordinates gives the companion sufficient test |g_E|<2l and |g_F|+4lwK/(L|g_E|)<w. This specializes the earlier lattice row test to a winding at each terminal.

In the preceding m-family choose the lower floor image t=10.9m−4, a=14m−4, so L=24.9m−4 and h=2. Then g_F=(6m+80)/L and g_E=(6m−64)/L. For m≥100, |g_F|<1, |g_E|<1, and 640/(6m+80)<1. The coupled rule therefore lights the pair for every real m≥100. At m=100 the prescription gives j=238, k=463, slope 33901/9944, E=575/2486, and F=17238/1243. Both gates are strict.

## Exact resonance in the vertical test

For an example where the coupled step loses its guarantee, let m≥100 and ε=1/100. Set x=(0,12,13,17,4799·17), x_S=A=1/20, x_T=13+A. Take H=4, d=1/1200, q=8m−ε, y₀=0, y₁=q, y₂=q+d, y₃=q+4, y₄=q+12m+ε, y_S=q+12m and y_T=ε. Here w=4, l=12. The lower floor choice is t=8m and a+K=12m. The rounded step has h=2 and g_F=0 exactly. For any m its companion bound 4lwK/(L|g_E|)=4.8 exceeds w.

In fact the inner vertical window itself misses for this choice, with any terminal signs. The attainable F values are 7.8+4.8n plus one of the offsets ±0.02±0.03. None belongs to (13,17). Using the other terminal floor or roof images changes t by at most 0.02 and a by at most 0.02. On the inner window |p|<(17+12)/4. The identity F=0.4(s−2lj)+0.6(b+2wk)+(0.4·δa−0.6·δt)p bounds the change in F from the same residue by less than 0.15. These choices still miss the inner window. This is a miss for the stated gate frame. It is not a proof against other gate frames, or against horizontal excursions.


## Subtract a terminal period before selecting the winding

The full vertical speed need not control the short-width test. Write W for the destination width, R for its height, Z₀ for the physical target height, and aₜ for its distance from the mouth. Use the orientation of the earlier horizontal test, with the appropriate reflected height coordinate for the chosen end. Subtract a speed λ₀=2Rn/W with integer n, and write λ=λ₀+e. At every side contact the subtracted terminal displacement is an integer multiple of 2R. At the target it contributes τaₜλ₀ modulo 2R for travel u=2WJ+τaₜ, τ=±1.

Suppose an entrance branch for the actual speed has F=f+De, a<e<b, with a>max(2H/min(aₜ,W−aₜ),H/D). Choose τ and an image sign so that the residual target Z, congruent to ±Z₀−τaₜλ₀ modulo 2R, lies in [R,2R]. This is always possible since reversing both signs negates the residue. If (Z−f)(b−a)/(ab)>4W, choose two consecutive distances from that progression as in the shorter-width test. The first side height is greater than H. The last side contact precedes the target by at least min(aₜ,W−aₜ), so its residual height is below 2R−H. All intermediate side contacts clear the openings, even when Z=2R. If Z=R the target itself is the first residual floor hit. Otherwise the two candidate floor locations differ strictly between W and 2W. This proves target matching from this end.

For example, a sufficient data-only bound follows from the additive group generated by 2Pₛ and 2RBₛ/W, where Pₛ is the source height and Bₛ the first-gate travel. In the discrete case call its spacing g. Integral combinations translate the source offset to any desired interval of length g, with one endpoint allowed. In the dense case use any interval of positive length, for example g=H in the following estimate. Choose a lower speed a₀>max(2H/min(aₜ,W−aₜ),H/D). Place the effective source offset in [−Bₛa₀−g,−Bₛa₀]. The first-gate window then lies above a₀ and below a₀+(g+2H)/Bₛ. It contains a middle branch piece of length at least H/D: either a full branch fits, or at most two pieces share length 2H/Bₛ. Since Z≥R and f<0, it suffices that

    RH > 4WD [a₀+(g+2H)/Bₛ]².                                 (3)

For commensurate lengths a Bézout identity selects the source translation and λ₀. For an irrational ratio, successive convergents supply integer combinations with nonzero magnitude below H; multiples of such a combination suffice. Unlike the unshifted test, this estimate can remain useful when both marks recede from the middle.

The preceding exact-resonance example with x_S=A=1/20 illustrates the stronger branch-specific version. Shoot from T into the left terminal. Set λ₀=160P/12=(40/3)P. The effective source offset is −β+Aλ₀=2/75. For 5<e<9 the first gate clears. The signed middle ordinate varies by only 4.2 before reductions modulo 8, so one branch has length at least 2. On it f<0. Choose travel u=24J+B with B=239/20. Its residual target is Z=5P/3−ε, since Bλ₀=(478/3)P. The interval of eligible u has length greater than 2Z/81>48 for every m≥100. Here min(B,12−B)=1/20 falls below the conservative distance required by the general test. The first side contact exceeds −4+12·5>4. The last lies below Z<2P−4. The two floor positions give a regular hit. Thus this exact vertical resonance also has a horizontal chord.

## Frontier

The unresolved implication is that a source translation, an admissible middle branch and a terminal target image with enough room to round must coexist at one end. The following variation isolates why neither the small vertical step nor a uniformly small effective horizontal speed follows from the gap ordering alone.

Keep the walls and heights of the exact-resonance example. Put B=2wP/R, x_S=l−B and A=lR/(159P), x_T=x₂+A, with R=q+H and P=y₄−y₁. These are interior marks for m≥100. The vertical center spacing remains 4.8, with the same center 7.8 and sign offsets now bounded by 0.4x_S+0.6A<0.06. The travel perturbation remains below 0.15 on the inner window. Hence the inner window still misses. On the right, translations of the source offset generate the group 2Pℤ because RB/(wP)=2. On the left they generate (2R/159)ℤ because PA/(lR)=1/159. In each case the source is within a bounded distance of the *half* source period. The denominators 1 and 159 are odd. The distance to the translation group therefore grows linearly in m at each end. Both first-gate travels stay bounded above and away from zero. Consequently every full-period subtraction still needs effective speed of order at least m in magnitude. The eligible short-width interval is O(1/m) at either end, uniformly in the source image, for residual target Z≤2R (or 2P at the left end). This defeats the short-width guarantee. It does not exclude other winding choices or prove a joint miss.

This residual has unbounded height-to-aperture ratios even after axis rescaling. The d262 certificate above covers the earlier family only. I have no finite residual certificate, simultaneous-miss example, or closure proof for 8052.
