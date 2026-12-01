**Prediction before counting.** I expect all 52 rank pairs to retain some unproved parameters, even though the return constructions cover parts of several charts.

# Staircase band coverage ledger

**Prediction before the confined-path audit, 2026-12-01.** I expect 52 rank charts to remain open. The width-independent path should remove additional metric parameters in 5964.

**Decision, 2026-12-01.** All 52 marked charts still need an all-length proof. D169 covers the other 1,487 of 1,539 charts. In the named 5964 chart, one path survives five independent support motions while three normalized core coordinates stay fixed. Across the full space of each chart, an interior lip can move through the straight chord. The 52-row table lists every remaining parameter and the available metric certificates. [D169 review, §§1–3](../d169-review-d15r3/review.md) · [D169 staircase-band rows](../d169-review-d15r3/checks.log)

## Exact chart list and parameter ranges

Use independent strictly increasing integer supports starting at x₀=y₀=0. On either axis, rank 2k means coordinate sₖ. Rank 2k+1 means an integer in [sₖ+1,sₖ₊₁−1]. An empty integer interval gives no placement. In the table, i and j vary independently through the stated inclusive ranges. S is the upper mark. The row profile lists closed x-spans **from top to bottom**, using support indices. For example, 23 means [x₂,x₃]. The profile determines both the openings and the solid portions of each wall.

Every row admits the direct clearance test below. The two terminal columns in the last column refer to the axes of Astra's lemma: X means left-to-right columns, and Y means top-to-bottom rows. Listed rank conditions check the two *offset* hypotheses and the existence of an intervening slab. A passing connector and its wall tests are still required. F and R denote the floor and floor-then-roof inequalities below.

| Mask | Row profile | S | T | Charts | Applicable metric certificates |
|---|---|---|---|---:|---|
| 94 | 01/02/13 | (1,i), i=3…5 | (j,1), j=3…5 | 9 | X if j=5. Y if i=5. |
| 764 | 01/02/03/23 | (1,7) | (5,j), j=1…3 | 3 | X throughout. Y if j=1,3. |
| 726 | 01/02/12/13 | (1,i), i=5…7 | (j,1), j=3…5 | 9 | F and R throughout, with the upper gate for i=7. X if j=5. Y if i=5,7. |
| 766 | 01/02/03/13 | (1,7) | (j,1), j=3…5 | 3 | X if j=5. Y throughout. |
| 766 | same | (1,7) | (5,i), i=2…3 | 2 | X throughout. Y if i=3. |
| 5112 | 01/02/04/34 | (1,7) | (7,j), j=1…3 | 3 | X throughout. Y if j=1,3. |
| 5964 | 01/03/23/24 | (1,i), i=5…7 | (j,1), j=5…7 | 9 | F and R throughout, with the upper gate for i=7. Also exchange axes and marks. X if j=5,7. Y if i=5,7. |
| 6140 | 01/03/04/24 | (1,7) | (j,1), j=5…7 | 3 | X if j=5,7. Y throughout. |
| 6140 | same | (1,7) | (7,i), i=2…3 | 2 | X throughout. Y if i=3. |
| 14334 | 02/03/04/14 | (i,7), i=1…3 | (7,j), j=1…3 | 9 | X if i=1,3. Y if j=1,3. |

The disjoint mask counts are 9+3+9+5+3+9+5+9=52. The table gives the exact remainder **in chart names**. Within each chart the obligation is universal over the integer ranges above, with proved metric subsets removed. The count gives no lower bound on tuples that defeat every possible terminal construction. [Original rank and opening ledger](staircase-band-certificate.md) · [Parallel coverage ledger for 8052 and stacked halls](return-coverage-ledger.md)

## Free dimensions for each of the 52 placements

The whole-chart remainder is **52**. For each row, start with every positive integer support gap on both axes. Masks 94, 764, 726 and 766 have respectively 3+3, 3+4, 3+4 and 3+4 gaps. Each other mask has 4+4. Add the independent mark offsets in column three. Each offset ranges from one through its containing gap minus one. All other mark coordinates equal their indicated support. Thus the table specifies the original lattice domain without a common-scale assumption.

To identify which walls may move while both marks stay fixed, normalize S to (0,1) and T to (1,0) by translation and positive independent axis scalings. Write Xₕ and Yₕ for the resulting supports. Each normalized support is an independent ordered rational variable except for the pins in column four. On the x-axis compare 2h to the x-ranks of S and T. This puts Xₕ in (−∞,0), (0,1), or (1,∞), with equality at a listed pin. On the y-axis use the y-ranks of T and S in that order. Every such rational tuple lifts to integral data by clearing the two axis denominators. Column five counts these independent normalized variables. Axis scaling preserves specular reflection at horizontal and vertical walls.

D denotes the direct clearance test. X and Y denote Astra's conditional terminal tests. F and R denote the earlier bottom floor and roof tests. A and P denote the confined paths derived below. Each entry gives the ranges to subtract from that row. No entry certifies its entire row.

| Mask | S → T ranks | Free mark offsets in addition to all gaps | Pinned normalized supports | Free normalized dimensions | Metric tests |
|---|---|---|---|---:|---|
| 94 | (1,3) → (3,1) | sₓ, sᵧ, tₓ, tᵧ | none | 8 | D, A |
| 94 | (1,3) → (4,1) | sₓ, sᵧ, tᵧ | X2=1 | 7 | D, A |
| 94 | (1,3) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 8 | D, X, A |
| 94 | (1,4) → (3,1) | sₓ, tₓ, tᵧ | Y2=1 | 7 | D, A |
| 94 | (1,4) → (4,1) | sₓ, tᵧ | X2=1, Y2=1 | 6 | D, A |
| 94 | (1,4) → (5,1) | sₓ, tₓ, tᵧ | Y2=1 | 7 | D, X, A |
| 94 | (1,5) → (3,1) | sₓ, sᵧ, tₓ, tᵧ | none | 8 | D, Y, A |
| 94 | (1,5) → (4,1) | sₓ, sᵧ, tᵧ | X2=1 | 7 | D, Y, A |
| 94 | (1,5) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 8 | D, X, Y, A |
| 764 | (1,7) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, X, Y, A |
| 764 | (1,7) → (5,2) | sₓ, sᵧ, tₓ | Y1=0 | 8 | D, X, A |
| 764 | (1,7) → (5,3) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, X, Y, A |
| 726 | (1,5) → (3,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, Y, F, R, P |
| 726 | (1,5) → (4,1) | sₓ, sᵧ, tᵧ | X2=1 | 8 | D, Y, F, R, P |
| 726 | (1,5) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, X, Y, F, R, P |
| 726 | (1,6) → (3,1) | sₓ, tₓ, tᵧ | Y3=1 | 8 | D, F, R, P |
| 726 | (1,6) → (4,1) | sₓ, tᵧ | X2=1, Y3=1 | 7 | D, F, R, P |
| 726 | (1,6) → (5,1) | sₓ, tₓ, tᵧ | Y3=1 | 8 | D, X, F, R, P |
| 726 | (1,7) → (3,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, Y, F, R, P |
| 726 | (1,7) → (4,1) | sₓ, sᵧ, tᵧ | X2=1 | 8 | D, Y, F, R, P |
| 726 | (1,7) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, X, Y, F, R, P |
| 766 | (1,7) → (3,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, Y, A |
| 766 | (1,7) → (4,1) | sₓ, sᵧ, tᵧ | X2=1 | 8 | D, Y, A |
| 766 | (1,7) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, X, Y, A |
| 766 | (1,7) → (5,2) | sₓ, sᵧ, tₓ | Y1=0 | 8 | D, X, A |
| 766 | (1,7) → (5,3) | sₓ, sᵧ, tₓ, tᵧ | none | 9 | D, X, Y, A |
| 5112 | (1,7) → (7,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 5112 | (1,7) → (7,2) | sₓ, sᵧ, tₓ | Y1=0 | 9 | D, X, A |
| 5112 | (1,7) → (7,3) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 5964 | (1,5) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, F, R, P |
| 5964 | (1,5) → (6,1) | sₓ, sᵧ, tᵧ | X3=1 | 9 | D, Y, F, R, P |
| 5964 | (1,5) → (7,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, F, R, P |
| 5964 | (1,6) → (5,1) | sₓ, tₓ, tᵧ | Y3=1 | 9 | D, X, F, R, P |
| 5964 | (1,6) → (6,1) | sₓ, tᵧ | X3=1, Y3=1 | 8 | D, F, R, P |
| 5964 | (1,6) → (7,1) | sₓ, tₓ, tᵧ | Y3=1 | 9 | D, X, F, R, P |
| 5964 | (1,7) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, F, R, P |
| 5964 | (1,7) → (6,1) | sₓ, sᵧ, tᵧ | X3=1 | 9 | D, Y, F, R, P |
| 5964 | (1,7) → (7,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, F, R, P |
| 6140 | (1,7) → (5,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 6140 | (1,7) → (6,1) | sₓ, sᵧ, tᵧ | X3=1 | 9 | D, Y, A |
| 6140 | (1,7) → (7,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 6140 | (1,7) → (7,2) | sₓ, sᵧ, tₓ | Y1=0 | 9 | D, X, A |
| 6140 | (1,7) → (7,3) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 14334 | (1,7) → (7,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 14334 | (1,7) → (7,2) | sₓ, sᵧ, tₓ | Y1=0 | 9 | D, X, A |
| 14334 | (1,7) → (7,3) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 14334 | (2,7) → (7,1) | sᵧ, tₓ, tᵧ | X1=0 | 9 | D, Y, A |
| 14334 | (2,7) → (7,2) | sᵧ, tₓ | X1=0, Y1=0 | 8 | D, A |
| 14334 | (2,7) → (7,3) | sᵧ, tₓ, tᵧ | X1=0 | 9 | D, Y, A |
| 14334 | (3,7) → (7,1) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |
| 14334 | (3,7) → (7,2) | sₓ, sᵧ, tₓ | Y1=0 | 9 | D, X, A |
| 14334 | (3,7) → (7,3) | sₓ, sᵧ, tₓ, tᵧ | none | 10 | D, X, Y, A |

## How to subtract a covered metric range

**Direct clearance, every row.** Let D=y_S−y_T. At each support yₖ strictly between the marks, intersect the two adjacent row spans to get [lₖ,rₖ]. The direct chord passes exactly when every such seam satisfies

    Dlₖ < (yₖ−y_T)x_S + (y_S−yₖ)x_T < Drₖ.

The endpoints already lie inside the room, including marks on a seam. Each intervening row is convex. The chord increases strictly in x and decreases strictly in y, so it cannot reflect tangentially at an excluded endpoint. This is the zero-reflection clearance calculation. D169's rank certificates already remove every chart absent from the table. [D169 theorem and scope](../d169-review-d15r3/review.md)

**Astra's terminal criterion, X and Y.** Use the two slabs containing the marks in the indicated axis. A strict inward offset requires an odd longitudinal rank. A positive connector width requires that the slab indices differ by at least two. These two comparisons give the X and Y entries above. A support line inside a different, wider terminal requires its own wall check.

For a proposed regular connector crossing between the inner faces, read both gate intervals from the adjacent spans. At each terminal let W be its slab width, A the inward mark offset, E the entry ordinate and Z the mark ordinate. Interchange the axes for Y. With inherited transverse sign σ and common absolute slope p, require all of the following:

1. E is strictly inside the gate. The positive travel U satisfies U ≡ ±A modulo 2W and Z=E+σpU.
2. The terminal leg stays between its caps. At each kW<U, E+σpkW lies on smooth solid wall. Test the far face for odd k and the mouth face for even k.
3. For a side bordering another slab, remove that neighbor's closed span from the open side interval to obtain its smooth solid part. An exterior side has no neighbor. Both terminal legs must match the same connector.

These are conditional certificates. The common-floor formula for 6623 requires a common floor over the relevant columns and its pivot and roof inequalities. A full-width or full-height exterior floor is absent from every profile here. The 8052 rounding bands use its specific mouth heights and far-wall opening. A subpassage must satisfy its own inequalities before either specialization gives coverage. Neither cited specialization proves a full row of this ledger. [Terminal-return lemma](terminal-return-lemma.md) · [Single-return criteria (1)–(3)](single-return-criterion.md)

**Floor and two-return ranges, masks 5964 and 726.** Their middle three spans, from upper to lower, are [0,b], [c,b], [c,d]. For 5964 use (c,b,d)=(x₂,x₃,x₄). For 726 use (x₁,x₂,x₃). Both have the same top cap [0,x₁]. The two proofs only use these wall positions and the smooth parts of the terminal floor and roof. This verifies the transfer across the two profiles. [Floor-return phase calculation](mask5964-floor-return.md) · [Two-return clearance test](mask5964-two-return.md)

Set w=b−c, V=d−c, h=y₁, a=y_S−y₂ and L=y_S−y₁. For F put t=h+y_T. For R put t=3h−y_T. Choose a terminal image v=±(x_T−c)+2nV. For ranks i=5,6 use u=±x_S+2kb−c. For i=7 use s=±x_S+2m x₁ and u=s+2kb−c. All image indices are integers. Compute

    j = nearest integer to (u+Lv/t)/(2w)
    λ = (v+2jw−u)/(L+t)
    r = v−tλ
    φ(z) = dist(z,2Vℤ).

Either nearest integer works for the rounding bound. Check the following strict inequalities with the chosen images:

| Event | Required range |
|---|---|
| Leave top cap, i=7 only | abs(s+(y_S−y₃)λ) < x₁ |
| Enter narrow row at y₂ | 0 < u+aλ < 2w |
| Enter terminal at y₁ | abs(r) < w, automatic since abs(r) ≤ tw/(L+t) |
| Reflect on the floor, F and R | 0 < φ(r+hλ) < V |
| Reflect on the solid roof, R only | w < φ(r+2hλ) < V |

At the extra top gate, the narrow and broad folds both equal absolute value near their shared wall at zero. At y₂ they fold about b, and at y₁ they fold about c. The endpoint identity r+tλ=v reaches T. The coordinate at a shared smooth wall may reflect there. The strict window edges exclude the reflex ends. These formulas specify removable parameter ranges on all 18 indicated charts. The same test after transposition applies on 5964 because its cell matrix is symmetric. It exchanges the two marks and the independently chosen axis supports.

**Two explicit inclusions.** Both have rank i=j=6 on 5964.

- F covers levels (0,B,2B,2B+1,4B+1) on both axes for every B=4m, m≥1, with S=(B−1,2B+1) and T its transpose. The floor proof checks both gates and excludes corner hits for every m. [Floor-return family](mask5964-floor-return.md)
- R covers levels (0,2,8,9,17) on both axes with S=(1,9), T=(9,1). The slope 22/3 gives both gate remainders 1/3. Its floor and roof contacts have physical abscissas 11 and 43/3. The roof's solid interval is (9,17). The single-return obstruction includes arbitrary side windings on either axis. [Two-return proof](mask5964-two-return.md) · [One-return exclusion](single-return-criterion.md#mask-5964-control)

Positive independent scalings of the two axes preserve these reflection paths whenever the resulting data are integral. Each fixed witness also persists under sufficiently small changes of the supports and endpoints. Unfold its finite sequence of walls. Every intermediate crossing stays on the same smooth wall segment by strict clearance and continuity. Since both marks start inside the room, their two seam coordinates can move independently to either side. Thus each of the nine 5964 rank charts has a nonempty relatively open lit region, with lattice realizations after rational perturbation and scaling.

## Confined paths and the remaining parameter ranges

Write S=(s,z), T=(v,t). Every listed chart has s<v and z>t. The following tests specify metric subsets by strict inequalities. They use only the walls visited by the indicated path.

### A. Returns inside a broad row

This test applies to masks 94, 764, 766, 5112, 6140 and 14334. Their second row from the bottom has span [0,b] and vertical range [y₁,y₂]. Its upper and lower openings have spans [0,a] and [c,b]. Read (a,c,b) from the profile:

| Mask | a | c | b |
|---|---|---|---|
| 94 | x₁ | x₁ | x₂ |
| 764 | x₂ | x₂ | x₃ |
| 766 | x₂ | x₁ | x₃ |
| 5112 | x₂ | x₃ | x₄ |
| 6140 | x₃ | x₂ | x₄ |
| 14334 | x₃ | x₁ | x₄ |

Set H=y₂−y₁. For m≥1 full floor and roof cycles, unfold the vertical motion. Horizontal motion stays rightward throughout. Define

    Dₘ = z−t+2mH,    λ = (v−s)/Dₘ,    f = s+(z−y₁)λ.

Use the following exact range for this itinerary with strict entrances and smooth wall contacts.

1. At each upper interface yₖ with y₂≤yₖ<z, require s+(z−yₖ)λ inside the open overlap from the profile. When S starts on a seam, its rank already gives its interior position there.
2. Require f+2(m−1)Hλ<c and a<f+Hλ. Require f+(2m−1)Hλ<b.
3. If t<y₁, require c<f+2mHλ<b. If t=y₁, the last descent ends at T on the open seam. If t>y₁, it ends inside the broad row.

The floor contacts run from f to f+2(m−1)Hλ. The roof contacts run from f+Hλ to f+(2m−1)Hλ. Both lists increase. The inequalities put every floor contact on the left solid segment and every roof contact on the right solid segment. Linear interpolation gives legal segments in each row. The path ends at x=v by the definition of Dₘ. This is the arm-return construction from the widening proof with the terminal narrow strip omitted. [Width-independent construction](mask5964-return-growth.md#one-four-return-lemma-for-every-width)

**Range without a winding search.** Multiply each inequality by Dₘ>0. Each becomes affine in m. Their intersection is an interval, possibly empty or unbounded. Take the smallest integer m≥1 above all strict lower bounds and check the upper bounds and any constant inequalities. This decides A. The path stays in s≤x≤v and between min(t,y₁) and max(z,y₂). Every wall strictly beyond these bounds can move throughout its order range. Any lip extending into these bounds must still pass its stated inequality.

### P. Arm returns followed by a narrow passage

Masks 726 and 5964 have an additional row [c,b] between y₁ and y₂, followed by the terminal [c,d] below y₁. The arm now occupies y₂≤y≤y₃. Set a=x₁ and use (c,b,d) from the earlier F and R tests. Let H=y₃−y₂, B=b−c, p=z−y₂, and q=y₁−t. All four are positive for the listed ranks.

Use m=1 or 2 arm cycles, then descend through the passage. The terminal continuation can reflect on x=c. For each terminal sign ε=±1 put L=z−t+2mH. The admissible slopes satisfy

    λ = [c−s+2nB+ε(v−c)]/L,     n integral, λ>0.

Intersect the following open slope ranges:

    s+(z−y₃)λ < a                          if z>y₃
    a < s+(p+H)λ                            first roof
    s+(p+2(m−1)H)λ < c                      last floor
    c < s+(p+2mH)λ < b                      enter passage
    −B < ε(v−c)−qλ < B                      enter terminal

For a fixed m and ε, call the lower endpoint λₗ. Take n=floor((Lλₗ−c+s−ε(v−c))/(2B))+1. The resulting slope must lie below the upper endpoint. These four interval checks decide P. For 5964 also apply P after exchanging axes and marks. Transposition preserves that mask.

To verify the terminal step, let e=s+(p+2mH)λ−c denote the passage entry. After the passage, subtract 2nB from e+(y₂−y₁)λ. The result is r=ε(v−c)−qλ. Both rows fold by absolute value about x=c when |r|<B. On the final leg the signed coordinate runs from r to ε(v−c). Hence its maximum physical distance from x=c is at most max(|r|,v−c)<d−c. The outer terminal wall cannot intervene. The preceding inequalities put the arm contacts on their solid segments, as in A. This proves the test. For 726, a=c rules out m=2 in this rightward arm itinerary: the first roof precedes the last floor. Its m=1 test remains available.

**Five free supports in the named 5964 chart.** In normalized chart (1,6) → (6,1), fix only X₂=7/8, Y₁=1/8 and Y₂=7/8. The pins give X₃=Y₃=1. The following five normalized supports vary independently while the *same* four-return path works:

    X₀<0,    0<X₁<3/8,    X₄>1,    Y₀<0,    Y₄>1.

In the original witness the first roof contact has x=4 and the source has x=1, with horizontal mark separation eight. This gives the sharp upper lip bound (4−1)/8=3/8 for that trace. At equality the roof contact hits the lip vertex. Both arms avoid the other four moving supports. In P the original coordinates give m=2, n=5, ε=1, λ=3/2 and r=−1/2. Thus P also specifies neighborhoods where the three fixed core coordinates vary. Its strict inequalities persist under small independent motions of the two marks across their respective seams. For a source just above y₃ the extra cap inequality still holds because s<a. This reaches all nine 5964 rank charts after rational perturbation and scaling. [Witness contacts](mask5964-return-growth.md#one-four-return-lemma-for-every-width)

### Why avoiding every free support leaves 52 chart obligations

With the normalized marks fixed, column four pins at most one vertical support and at most one horizontal support in every chart. Each pin passes through an endpoint. A nonconstant coordinate starting at zero and ending at one cannot reverse solely on a single mirror at zero or solely on a single mirror at one. Reaching the same mirror a second time would require an intervening reversal elsewhere. The same argument holds with the endpoints interchanged. Therefore a path avoiding **every** wall on a freely moving support in this frame must be the direct chord. This statement still allows paths adapted to each inner geometry, including A and P.

There is an explicit range for failure of this full-avoidance test. For a row with rank ordinates j at S and l at T, retain each interface k satisfying l<2k<j. The spans in the mask table give the normalized opening [X_L,X_R] there. Along the direct chord X=1−Y. The exact residual of D is the following union of closed inequalities, intersected with the chart's ordered open ranges and pins:

    for at least one retained k:   Yₖ ≤ 1−X_R   or   Yₖ ≥ 1−X_L.

Each mask has a gate strictly between the mark heights that can block that chord in **every listed rank pair**:

| Mask | Gate | How to choose dimensions within the chart |
|---|---|---|
| 94 | y₁, left edge x₁ | s<x₁. Move the gate height relatively close to z. |
| 726 | y₂, left edge x₁ | s<x₁. Move the gate height relatively close to z. |
| 5964 | y₂, left edge x₂ | s<x₂. Move the gate height relatively close to z. |
| 764, 766, 5112, 6140 | y₃, right edge x₁ | v>x₁. Move the gate height relatively close to t. |
| 14334 | y₃, right edge x₂ | v>x₂. Move the gate height relatively close to t. |

In the first case the direct crossing abscissa tends to s. In the second it tends to v. Both misses are strict. Any intermediate support heights fit in the same open interval in their prescribed order. Rational choices scale to lattice examples. This proves failure of uniform avoidance without asserting that these examples defeat other certificates.

**Remainder and decision.** For each row of the 52-row table take its ordered rational support ranges, or equivalently its listed integer gaps and offsets. Remove the successful ranges of its lettered tests and the previously recorded lit instances. Retain the all-length obligation on that chart. The table is the exact list of chart names still missing a proof with the cited tools. It does not count tuples that miss every possible itinerary. The confined-path principle removes outer dimensions wherever a path clears the inner lips. It cannot by itself choose that path as the inner supports and mark offsets vary. The word remains open.
