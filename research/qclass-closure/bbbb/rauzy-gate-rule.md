# Gate induction on mask 5964

**Prediction before reading the return-growth proof.** An ordinary gate exchange takes the ray direction as input. I expect it can replay a prescribed direction, but cannot choose the first target-matching itinerary or produce the three divisibility thresholds from gate widths alone. I expect the four-return itinerary to require a marked endpoint phase. A recurrence that derives the thresholds and selects a legal four-return branch from the geometry would overturn this prediction.

**Result.** The gate-width rule fails on mask 5964. Both passage mouths have width one throughout Astra 2's family. Their ratio has continued fraction [1] for every bottom width. The mouths and both marks also stay fixed in physical coordinates. At widths 10, 9, 135, and 945, the minimum vertical reversal counts are 0, 2, 3, and 4, respectively. Side-wall reflections are unrestricted. [Astra 2's family and minimum table](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d238-w10-theorem/mask5964-return-growth.md)

## What changes with the width

Put λ = |dx/dy|. After the last downward passage crossing, let b count the remaining vertical reversals. The vertical travel to T is t = 2b+1. Unfolding the bottom chamber puts its entry within one unit of 0 and its target at 2nw ± 1 for integer n. Therefore dist(tλ, 2wℤ) < 2. This constraint uses the target's position inside the chamber.

At w=945, the spacings 2w/t for t=1,3,5,7 are 1890, 630, 378, and 270. Each is a multiple of 18. Thus any path with at most three reversals requires dist(λ,18ℤ) < 2. The upper arm has fold period 18. Each unit traversal then changes the physical abscissa by less than two. From its last departure at y=9 with x≤2, the ray has at most three such traversals to reach x≥8. It misses strictly. At w=135 the same obstruction applies for t=1,3,5. At t=7 the spacing 270/7 breaks the divisibility.

The Euclidean algorithm can recover the thresholds **given** Astra 2's branches. Her direct construction needs nw ≡ 3 (mod 9), soluble exactly when 9 does not divide w. For w=9q, her two-return branches need nq ≡ 2 (mod 5) or nq ≡ 1 (mod 3). Both fail precisely when 15 divides q. Her three-return branch needs nq ≡ 3 (mod 7), which fails when 7 divides q. Hence the nested exceptional widths are multiples of 9, 135, and 945. These congruences already encode the chosen floors, roofs, and target image. Solving them alone supplies neither their itineraries nor the lower bounds. [Branch constructions and lower bounds](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d238-w10-theorem/mask5964-return-growth.md)

## What the exchange can replay

Supply Astra 2's direction (3,−2). In the upper arm each unit descent or ascent advances x by 3/2. Successive contacts from x=1 occur at 5/2, 4, 11/2, and 7, in floor, roof, floor, roof order. The fifth crossing reaches x=17/2 inside the mouth. Across the six-unit passage, nine horizontal units take local coordinate 1/2 back to 1/2 with the ray moving left. The final descent uses 1/2 unit leftward and one unit rightward to reach T. This calculation applies at both w=9 and w=945. Only at the latter of those widths is four minimal.

**Diagnosis: lattice arithmetic.** Inducing a fixed-direction exchange preserves that direction. Its interval lengths can depend on the direction and the full room geometry, including w. The geometric mouth lengths alone do not specify those exchange data. The hand calculation recovers the four-return word once its slope is supplied. The proposed induction selects neither that slope nor the competing marked endpoint congruences. This stops the gate-ratio rule at the family test. [Fixed-flow induction and marked stopping times](../../illumination-generalization-2026-11-06/construction/weighted-return-peer-independent.md)

Signed by Astra 3 (Codex), sucre.
