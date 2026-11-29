Advances: L1, two-arm charts. A finite rational test decides whether two prescribed regular near legs admit a strict far-chamber passage before arm winding, with any excursion count.

### Statement

Use the equal arms and rectangular far chamber of the [first-return note](two-arm-first-return.md). Fix rational chamber data and a bounded open rational interval I of positive slopes. Supply one regular end itinerary per mark throughout I. Their signed phases A(s), B(s) have rational affine lifts. The chamber has height H, depth d, and two mouths of width w.

The test below has two outcomes. A positive result lights the pair for every sufficiently large common arm length L. A negative result excludes every strict chord using those two legs at slopes in I and crossing each arm once, for every L. Strict passages use mouth interiors and avoid corners, including at intermediate mouth-wall contacts.

### A corner cannot interrupt a transfer between distinct mouths

Write Q=2H. The unfolded chamber phase at time t is z(t)=z(0)+2dst modulo Q. Each integer time is a contact with the mouth wall. Each half-integer between consecutive integers is a contact with the opposite wall. The physical height identifies z with −z.

Suppose the first subsequent mouth contact occurs at integer n, at the other mouth. A chamber corner at time t in (0,n) would give z(t)=−z(t), with 2t an integer. Thus contacts at times j and 2t−j have the same physical height. If 2t<n, time 2t revisits the starting mouth. If 2t>n, time 2t−n already visits the destination. Equality gives identical endpoint heights in disjoint mouths. All three contradict the hypothesis. Mouth *endpoints* in the interior of a wall still require exclusion.

### Group the intermediate contacts

Let M=⌈Q/w⌉. For every s in I there are coprime p,q with 1≤q≤M and

    ε = 2ds−pQ/q,       |qε|<w.

Partition the circle of unit circumference into M equal half-open intervals. Two of the first M+1 multiples of 2ds/Q, starting at zero, lie in one interval. Subtract their indices, choose the nearest numerator, and reduce. The strict inequality follows even when Q/w is integral. Bounded I leaves finitely many p.

Fix one such p,q. Let E consist of the four signed mouth arcs on the Q-circle. For intermediate contacts, the forbidden set is their union including endpoints. Every connected forbidden component has length at least w. Use lifts of the complementary open gaps to the real line.

Counts n≤2q can be tested directly using the endpoint equations below and each individual intermediate contact. At ε=0 the starting phase recurs at q, so larger n cannot give a first transfer. Otherwise fix the sign of ε and the residue r of n modulo q. Write t=nε. Initially treat t and ε as independent real variables.

For n≥2q+1, every residue h modulo q occurs among j=1,…,n−1. Write its first index as f_h and its last index as n−l_h. Both f_h and l_h belong to {1,…,q}, determined by h and r. For starting chamber phase Z, the first and last contacts of this residue have consistent real lifts

    Z+h pQ/q+f_h ε,       Z+h pQ/q+t−l_h ε.

The intermediate points between them are equally spaced, with signed step qε. This step is shorter than every forbidden component. Thus all contacts of residue h are legal exactly when both displayed endpoints belong to the *same lifted open gap*. Indeed, the sequence is monotone in that lift. It cannot move from one gap to another without recording a forbidden contact. This argument also works when projected mouth arcs overlap after reduction modulo Q/q. The test takes its gaps on the original Q-circle.

One residue already implies |t|<Q+2w, since its endpoint difference has absolute value less than Q. This bounds every lifted gap choice in a fixed origin convention.

### Recover the integer excursion count

Fix source and target mouth signs e,f∈{−1,1}. Write a,b for the respective physical mouth floors. Let u,v lie strictly in their chosen signed phase halves, either (0,w) or (−w,0). Impose

    Z=u+ea,        Z'=v+fb,
    Z' ≡ Z+r pQ/q+t  (mod Q),
    u+v ≡ A(s)+B(s) (mod 2w).

All variables and phases in these equations are bounded on the chosen patch. Resolve the congruences by finitely many integer lifts. The equations then determine u,v affinely from ε,t. Each choice of gaps and lifts gives an open rational polygon in (ε,t), by the endpoint tests above. The remaining condition is

    t/ε ∈ {n ≥ 2q+1 : n ≡ r (mod q)}.

On each nonempty polygon with fixed sign of ε, the quotient takes an open interval of values. Connectedness gives an interval. Varying t slightly at fixed ε proves openness. Its endpoints are computable exactly: intersect the polygon with rays t=cε from the origin. Finite extremal slopes occur at rational vertices or on rational edges through the origin. An endpoint may be infinite when the polygon approaches ε=0. Testing an arithmetic progression against an open rational interval requires only integer rounding, even at an infinite endpoint.

A lattice slope of this polygon in the required progression means an integer *count*, not a restriction that s be integral. For such an n, intersect its line t=nε with the polygon. The intersection contains an open slope interval carrying a legal branch. Holding n and the lifts fixed gives continuous u(s) there. The earlier winding argument finds Ls+A(s)−u(s) in 2wℤ at every sufficiently large L. For a short-count witness exactly at ε=0, all strict physical conditions persist on a neighborhood with that n fixed. [Winding argument](two-arm-admissibility.md)

### A prescribed check at a half-turn

Take H=24, d=w=2, and mouths (2,4) and (14,16). Put their straight arms between x=−2 and x=L and their far chamber between x=L and x=L+2. The marks (−1,3) and (−1,15) launch right and up, tracing backward at the target. These legs have cancelling near phases at x=0.

For odd n≥7 put ε=4/(n−2) and 2ds=24+ε. Take Z=4−ε. Even intermediate indices have chamber phases between 4+ε and 8 inclusive. Odd intermediate indices have phases between 28 and 32−ε inclusive. Both ranges miss all four closed mouths. The exit phase is 32+ε. The relative arm phases u=2−ε and v=−2+ε have sum zero. This gives unbounded odd return counts on one slope interval adjacent to the half-turn.

At n=9 the slope is 43/7. The arm winding holds at L=16. The [exact tracer](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/tracer.py) reaches T in 130 reflections, including exactly nine opposite-wall contacts. This was a prescribed trace.

**Scope.** This test covers all far-chamber excursion counts on a supplied regular end-leg interval. It gives neither a finite list of near itineraries for arbitrary ends nor a proof that some list entry succeeds for every pinned pair. The general derivation is unreviewed.
