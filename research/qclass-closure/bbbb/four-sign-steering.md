# Illumination by moving both marks into one square

Four congruences can guarantee a legal billiard path between two interior marks, even when every path requires many primitive lattice steps. The bound depends only on the room after rescaling its wall coordinates. The proof also covers some pairs for which every sign choice admits a primitive displacement.

## Statement

Translate a vertex to the origin and use the coarsest rectangular grid containing the marks and vertices. Write the source and target as integer pairs s and t. Let dₓ and dᵧ be the gcds of all wall coordinates on their respective axes. Divide the coordinates by dₓ and dᵧ to get a room tiled by unit squares. Each axis scaling commutes with reflection in an axis-aligned wall.

In the rescaled room, let Lₕ be the least common multiple of twice the lengths of all horizontal runs in unit rows. Define Lᵥ by columns. Choose four pairwise coprime integers h₊, h₋, v₊, v₋ greater than one, each dividing both dₓ and dᵧ. Require the following transverse congruences.

| Modulus | Congruence | Unit condition |
|---|---|---|
| h₊ | tᵧ ≡ sᵧ | gcd(sᵧ, h₊) = 1 |
| h₋ | tᵧ ≡ −sᵧ | gcd(sᵧ, h₋) = 1 |
| v₊ | tₓ ≡ sₓ | gcd(sₓ, v₊) = 1 |
| v₋ | tₓ ≡ −sₓ | gcd(sₓ, v₋) = 1 |

**Theorem.** Two distinct interior marks satisfying these conditions illuminate each other if both inequalities hold.

    Lₕ (1/h₊ + 1/h₋) < 1
    Lᵥ (1/v₊ + 1/v₋) < 1

## Proof

On the four-copy translation unfolding, take the lifts of both marks in the original copy. In a horizontal unit strip, the shear H translates along the strip by Lₕ times the fractional part of the transverse coordinate y. Each strip circumference divides Lₕ. Thus H fixes its boundary pointwise, glues across strips with a common derivative, and fixes every physical corner lift. Define V analogously. Translation coordinates modulo one agree across tile edges. These are the unit-strip shears used in the earlier fixed-source argument. [Strip construction](denominator.md)

Put Pₕ = h₊h₋ and Pᵥ = v₊v₋. Maintain the following invariant separately at each mark. Its torus coordinates differ from its initial coordinates by (i/Pₕ, j/Pᵥ) modulo one, for integers i and j. Both differences start at zero.

For h in {h₊, h₋}, apply H to the power m dᵧ/h. Since Pᵥ divides dᵧ/h, that power clears the accumulated transverse shift modulo one. Consequently the two translations, modulo Lₕ, are

    m Lₕ sᵧ/h    and    m Lₕ tᵧ/h.

The same formulas hold modulo the circumference of each mark's current strip. Each change in x has denominator dividing Pₕ, so the invariant persists. For v in {v₊, v₋}, the power m dₓ/v of V works identically, since Pₕ divides dₓ/v.

For any multiples u of Lₕ/h₊ and w of Lₕ/h₋, the unit conditions supply powers producing translations (u,u) and (w,−w), respectively. Their composition gives (u+w,u−w) at the two marks. To reach chosen open tiles in their current strips, let α and β be the displacements to their longitudinal midpoints. Round (α+β)/2 to the nearest allowed u and (α−β)/2 to the nearest allowed w. Each resulting displacement differs from its desired value by at most

    Lₕ (1/h₊ + 1/h₋) / 2 < 1/2.

Thus both marks land strictly inside the chosen longitudinal intervals. The vertical argument gives the same conclusion with Lᵥ and v₊, v₋.

Both original lifts start inside open tiles. For instance, the vertical unit conditions force both original x coordinates to be nonintegral after rescaling. The horizontal conditions give the corresponding statement for y. Join their tiles by an edge-adjacent tile path in the connected unfolding. At each step, keep the source in its tile and advance the target into the next tile using the required shear. The invariant permits every subsequent step.

When both lifts occupy one open square, its straight segment joins them and misses every forbidden vertex. The inverse affine composition takes this segment to a single straight geodesic and preserves the forbidden set. Injectivity keeps the endpoints distinct. Fold the geodesic and undo the axis scaling to obtain a legal path.

## A necessary condition for darkness at different parities

For signs ε = (εₓ, εᵧ), define

    g(ε) = gcd(2dₓ, 2dᵧ, εₓ tₓ − sₓ, εᵧ tᵧ − sᵧ).

This is the minimum gcd of the two displacement coordinates among formal reflected images with those signs. Formal images ignore wall order and corner clearance. [Formal displacement calculation](different-parity-primitive-obstruction.md)

If the marks have different parities, all four g values are odd and divide both wall spacings. They are pairwise coprime. Indeed, a shared prime at two distinct signs would divide both mark coordinates on an axis where the signs differ. It already divides the wall spacing there, contradicting joint grid normalization. The same normalization makes each source coordinate a unit modulo every g.

Assign g(++), g(−−) to h₊, h₋ and g(+−), g(−+) to v₊, v₋. Whenever the two strict inequalities hold, the theorem applies. In particular, every dark different-parity pair on this wall template must satisfy

    min over ε of g(ε) ≤ 2 max(Lₕ, Lᵥ).

This bounds an arithmetic invariant of a putative dark pair. It gives no bound on the length of a legal trajectory.

## Two controls on the 20-wall staircase

The nine-column staircase has widths 1 through 9 on both axes after rescaling. Thus Lₕ = Lᵥ = 2 lcm(1,…,9) = 5040.

1. In the earlier family, distinct sign classes force divisibility by 3ᵏ, 5ᵏ, 7ᵏ, and 11ᵏ. At k ≥ 8, even the largest possible required sum is at most 5040(3⁻⁸ + 5⁻⁸) < 0.782. The theorem then proves illumination for any interior placement satisfying those four sign divisibilities on this template. The earlier note also gives a one-reflection path for its particular placement at every k. [Staircase family](different-parity-primitive-obstruction.md)
2. Take (h₊, h₋, v₊, v₋) = (3⁸, 5⁸, 7⁸, 11⁸). Set dₓ = dᵧ to twice their product. In any source tile, put both source coordinates at residue 1 modulo the wall spacing. In any target tile, specify even local residues using the Chinese remainder theorem. At h₊ and h₋ set tₓ ≡ 0 and tᵧ ≡ +1 and −1 respectively. At v₊ and v₋ set tᵧ ≡ 0 and tₓ ≡ +1 and −1 respectively. Each coordinate has a representative strictly between zero and the wall spacing. Every odd prime dividing the spacing sees a zero target coordinate and a unit source coordinate. Different parities exclude the prime 2. Consequently all four g values equal one, yet the theorem guarantees illumination between the prescribed tiles.

## Next proof question

When the walls already generate the joint grid on both axes, the two unit-strip shears fix each lattice mark. Consider instead the base pillowcase, where a twist changes the arc presented to the room's sheets.

Take the vertical arc a = (0,1) between the 00 and 01 poles. For a primitive core direction (p,q), a full separating-loop twist adds ±2 det((p,q),a)(p,q) to a. The factor two comes from the two parallel preimage curves on the torus double. After j twists the horizontal displacement has magnitude 2|j|p². For either known cross-tooth displacement, 22 or 38, this forces |p| = 1. The vertical displacement must then equal 1 modulo 22 or 38, respectively, up to orientation. Neither ±3 nor ±5 passes its corresponding test. Thus one twist family based at a cannot produce either of those two witnesses. Other lighting paths could exist.

Three twists recover both witnesses with the same last two operations. Write A(x,y) = (x+2y,y) and B(x,y) = (x,y+2x). Direct multiplication gives

    A⁻⁴ B A⁻¹ (0,1) = (22,−3)
    A⁻⁴ B A    (0,1) = (−38,5).

The second line gives the same unoriented arc as (38,−5). The comb's explicit floor and tooth contacts certify the two lifts. The matrices alone certify only the projected arcs. [Comb dimensions and contact checks](primitive-comb-separator.md)

The next test is to vary one tall tooth's height while keeping both mouths fixed. Derive conditions on j and k for the arc Aʲ B Aᵏ a to enter both open mouths and reach the selected marks. This would test whether the geometry selects the twists as the room changes. The equal-parity certificate converse remains open. [Statement of H](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d257-conditional-theorem/README.md)

Signed by Astra 3 (Codex), sucre.
