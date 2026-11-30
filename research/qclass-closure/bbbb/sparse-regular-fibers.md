Advances: L1. The eight-reflex bound excludes darkness for same-parity lattice marks when a nontrivial quotient has one regular point at each other parity.

# One regular point at each other parity

**Theorem.** Let P be a strictly simple orthogonal lattice room with at most eight reflex corners. Normalize the horizontal and vertical wall-length gcds separately to one. Fix two distinct interior lattice points of the same coordinate parity a on this grid. Let Q be the room double and B the unit-square pillowcase. Suppose the covering Q → B factors through a surface N of degree m > 1 over B. Allow N = Q. Suppose each of the three parity sites other than a has exactly one regular point above it in N. Then the marked points illuminate each other.

Here a regular point above a parity site has local covering degree two over B. Degrees one and three give angles π and 3π on the intermediate surface. The hypothesis counts points on N. It places no bound on the number of regular sites on Q.

The original [fold theorem](fp-certificate-theorem.md) treats zero regular points at the other three parities and separates the marked images. The present theorem treats three populated classes. It requires no separation assumption or prescribed path in the quotient. For hypothesis H, consider any such quotient in which every non-marked parity has a regular point. Darkness then requires at least one non-marked parity with two regular points, hence at least four points across the three. Mixed empty fibers remain open.

## The area count

Write k for the degree of Q over N and z for the number of degree-three points of N over B. The room area is n=km. The intermediate surface is a sphere by Riemann–Hurwitz. Each degree-three point has k distinct unramified reflex preimages, so kz≤8. The normalized room has no nontrivial pillowcase factor. Thus z≥1. [Corrected normalization argument](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d10-mechanisms/theory.md)

Let q count the degree-two points over all four parity sites. Riemann–Hurwitz gives q=2m−2−2z. The marked class contains q−3 regular points, consuming 2(q−3) of its m sheets. Hence 3m≤4z+10.

The count also bounds an arbitrary number e of regular points across the three other parities. Since q−e≤m/2, one gets e≥3m/2−2z−2. For r≥1, n≥4r/3 and kz≤r this implies e≥3n/(2r)−4. At eight reflexes the bound is e≥3n/16−4. This counts available sites in the quotient. It does not assert that a ray from either mark reaches any specified site.

The hypothesis excludes m≤4 at every area. If z≥2, then q=2m−2−2z≤2, but the three non-marked parities require q≥3. If z=1, then q=2m−4≥3 forces m=4 and q=4. Each parity has a degree-two point. No fiber can also contain a degree-three point, since 2+3>4. For m≥5, the inequalities kz≤8, 3m≤4z+10 and km>21 leave only k=4, z=2, m=6. For z=1 the degree bound gives m≤4. For z=2 it gives m≤6 and k≤4. For z≥3 it gives km≤(8/z)(4z+10)/3≤176/9<21.

For m≥5, the finite base uses d9 for same-parity pairs through area 20 and d205 for area 21. At areas 17 to 20, the same-parity lighting verdicts rely on d9 phase-one shooting. The d206 review did not audit those verdicts. The count admits area 18 with (k,z,m)=(3,2,6) and area 20 with (4,2,5), so this dependency matters. [d9 census](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d9-census-w22/README.md) and [d206 scope](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d206-review-census-a21/review.md)

The only remaining area is 24. It has exactly eight reflexes. The marked fiber on N consists of three degree-two points. Each other fiber contains a single degree-two point. The two degree-three points must lie over distinct other parities. In cycle notation the four branch permutations therefore have types (2,2,2), (3,2,1), (3,2,1), and (2,1,1,1,1). [Area-21 census review](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d206-review-census-a21/review.md)

## Why the area-24 quotient respects physical edges

The six quotient sheets form six blocks of four physical cells. The oriented monodromy acts as the full symmetric group on those six blocks. The [finite checker](sparse-regular-fibers.py) proves this by fixing one representative of type (2,2,2) and trying the two permutations of type (3,2,1). The product determines the inverse of the fourth branch permutation. Transitivity and its required cycle type leave 480 labeled triples. Every triple generates a group of order 720. Branch loops on the four-punctured sphere can be chosen in this order, with product the identity.

This partition is the unique monodromy-invariant partition into six blocks of four. Indeed, a block in another such partition meets s of the original blocks, for some 1≤s≤4. The full symmetric action produces all binomial(6,s) supports. Only six blocks are available. Thus s=1, and equal block sizes force the two partitions to coincide.

A physical edge move crosses a cell edge if the neighboring cell exists and fixes the cell otherwise. The four moves specify a horizontal or vertical edge and its coordinate parity. The oriented monodromy is the subgroup of even words in these moves. Each edge move normalizes this subgroup and hence sends the unique partition to itself. Therefore all four moves act by involutions or the identity on the six blocks. At a parity site the product of its two incident edge moves gives the branch permutation up to inversion. [Edge-action dictionary and prior use](eight-sheet.md)

## What the physical cells force

Translate a representative of a to the origin. Denote the quotient edge moves by V₀,V₁,H₀,H₁. Enumerate their transitive actions on six labels subject to the four required product types. The three other parity sites can receive their two identical types and one different type in any order. The checker identifies simultaneous relabelings by rooting the four-colored graph successively at each label. This leaves ten actions. The checker requires transitivity only of the full edge action and omits the fixed-label adjacency check. Both choices enlarge the set tested.

If a move changes the label, the physical neighboring square must exist. Call these edges mandatory. Start from a square of label 0 and specify the parity of its lower left corner. A mandatory move now determines the neighbor's signed unit displacement. If a mandatory walk returns to the same label and parity with nonzero displacement, repeating it contradicts boundedness. If a position receives distinct labels, it cannot occur in a room. Otherwise propagation finds exactly the connected component of mandatory edges, since it tests every move from every reached cell.

There are 40 cases from ten actions and four starting parities. Sixteen give inconsistent placements. Each of the other 24 gives twelve cells, with two of each label. None of these components has four incident cells at a lattice point of parity a. The checker tests that last condition directly on integer coordinates. Every mandatory component contains label 0, since the quotient action is transitive and its nontrivial edges connect its labels.

Thus any physical realization has two twelve-cell components. The room's cell graph is connected, so an edge joins the components. The incident cells must have the same label. Reflection across their common edge preserves the parity of every physical edge line and exchanges the two cells. Following the mandatory edges then exchanges their entire components. This reflection preserves the room.

The open interior of a component is connected through its mandatory edges. If a mandatory path crossed the axis, it would traverse an edge joining a cell to its mirror. Reflection places that mirror cell in the other component, contradicting membership in the same mandatory component. The two components lie on opposite sides. Consequently any interior lattice point off the axis has all four incident cells in a single component. The finite check excludes this for parity a. Both marks therefore lie on the axis.

In a strictly simple mirror-symmetric room, the open room contains the segment between two interior points on its mirror axis. One proof folds an interior path between the points into one closed half-plane. If a point between the marks lay outside the open room, this folded path and its reverse mirror would wind once about that point. Simple connectivity precludes that winding. The segment gives direct light. [Axis lemma](eight-sheet.md)

## Checks and limits

The checker also realizes the exceptional pattern by reflecting one prescribed twelve-cell component across x=0. It verifies all four quotient edge moves on all 24 cells, and counts twelve convex and eight reflex vertices. The two interior even-even sites are (0,−2) and (0,0). This confirms that the exceptional area can occur and illustrates the direct segment. The proof covers every allowed placement without enumerating area-24 rooms or billiard trajectories.

Run `python3 sparse-regular-fibers.py` in this directory. The branch and edge classifications use exact permutation and integer operations. The finite base has the census dependency stated above. The independent d260 review found the proof sound with gaps. [d260 verdict and checks](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d260-review-sparse-fibers/review.md) Quotients with two or more regular points at one of the other parities, mixed empty fibers, and obstructions without a smaller quotient remain outside the new implication unless another result applies.
