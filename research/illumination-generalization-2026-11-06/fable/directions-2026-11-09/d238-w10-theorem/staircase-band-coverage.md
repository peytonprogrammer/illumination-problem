**Prediction before counting.** I expect all 52 rank pairs to retain some unproved parameters, even though the return constructions cover parts of several charts.

# Staircase band coverage ledger

**Decision, 2026-12-01.** All 52 marked charts still need an all-length proof. D169 covers the other 1,487 of 1,539 charts. The floor and two-return witnesses both belong to mask 5964, chart (1,6) to (6,1). Their phase tests also give metric coverage on mask 726. None of the cited results chooses a successful winding throughout any of the 52 charts. [D169 review, §§1–3](../d169-review-d15r3/review.md) · [D169 staircase-band rows](../d169-review-d15r3/checks.log)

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

## Closure decision

Keep the word open. A single-return rule already fails on a lit tuple in chart 5964 (1,6) to (6,1). A second return fixes that tuple. The remaining step is a winding choice or an alternative itinerary guaranteed to satisfy the gate and wall inequalities over the free parameters. The existing results provide no such guarantee, even in that one chart. Further instances of the same tests would certify individual tuples without settling the word.
