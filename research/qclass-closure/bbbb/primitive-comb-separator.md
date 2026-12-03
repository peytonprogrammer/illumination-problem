# A sheet-cycle test on primitive 20-wall rooms

**Result.** An unbounded family of normalized 20-wall rooms has full symmetric sheet monodromy. Every essential simple loop separating parity 00 from parity 01 misses at least four sheets in its largest cycle. Nevertheless, every pair of interior marks in those two classes has a single primitive lighting arc. This tests the different-parity part of hypothesis H. The argument makes no claim about the remaining pairs in these rooms.

## Why test a separating loop?

On the room double over the unit pillowcase, a given outgoing simple arc at an interior physical mark has four incident sheet choices. Fix a simple arc between two distinct pole classes. Choose an essential simple loop that separates those poles and crosses the arc once. Label sheets at the crossing. Transport the four choices from each endpoint to get sets U and V, each of size four.

Let h be the sheet permutation around the loop. Twisting the arc j times around it inserts hʲ, up to orientation. Thus some twist joins the marks exactly when one cycle of h meets both U and V. A twist preserves simplicity. On the pillowcase its arc class has a straight primitive representative: equivalently lift to the torus and apply the corresponding integral shear to a reference arc. Its open part misses all four poles and hence every physical corner. The criterion concerns this twist family. Other arcs may also work. [Pillowcase arc dictionary](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d70-writeup/RESULTS.md) · [Earlier twist and face tests](l1-twist-existence.md)

A cycle of length at least n−3 would suffice for every such U and V in degree n. That would convert the L's single-cycle argument into a test at projected corner positions. The following rooms rule out this sufficient condition even when the full sheet group is Sₙ.

## The family

For any prime p≥29 use a base rectangle [−1,2p−29] × [−1,0]. Attach four rectangular teeth along y=0:

| x interval | height |
|---|---:|
| [0,4] | 3 |
| [6,8] | 1 |
| [10,12] | 1 |
| [14,18] | 3 |

The boundary is strictly simple. The eight tooth bases give eight reflex corners, so W=20. The teeth have total area 28 and the base has area 2p−28. The unit left shoulder and the unit base height give separate axis normalization.

| Site | Convex corners f | Reflex corners z | f−z |
|---|---:|---:|---:|
| 00 | 0 | 8 | −8 |
| 01 | 8 | 0 | 8 |
| 10 | 2 | 0 | 2 |
| 11 | 2 | 0 | 2 |

In degree n=2p the pole permutations have cycle lengths 1,2,3. The fixed points come from convex corners and the triples from reflex corners. Every site also has a transposition, since n>24.

**Primitivity.** A nontrivial invariant block size would be p or 2. Two blocks cannot be exchanged by any pole generator: each generator has an odd cycle. This would make the two blocks invariant under the whole transitive group. For blocks of size two, the map exchanging the partners in every block would commute with the whole group.

Use the usual cell labeling of pole loops. The cells fixed by both the 10 and 11 generators are exactly the two end cells of the base rectangle. Only the left one belongs to a triple at 00, at the tooth base (0,0). The 00 vertex of the right end cell is on a smooth horizontal wall. A commuting permutation must fix the uniquely distinguished left end cell. Transitivity then makes it the identity, excluding the partner exchange. [Cell labeling and pole loops](cert-a.md)

The reviewed d99 bound now gives Aₙ inside the group: the action is primitive, n≥49, and r≤8. At 00 the number of transpositions is p−12, which is odd. Hence the group is Sₙ. In particular, merging even one regular transposition in a group-invariant equivalence merges all sheets. This is the project's primitive BBBB branch. [D99, claim 1a](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d99-review-split/review.md)

## Every separating loop has at least five cycles

An essential simple loop separating 00 from 01 bounds a disk containing 00 and precisely one of 10 and 11. Write c for the number of components of its disk preimage and k for the total number of boundary circles. The preimage lies in the room double, a sphere, so its Euler characteristic is 2c−k. A degree-n pole permutation with f fixed points and z triples contributes (n−f+z)/2 to ramification. The disk version of Riemann–Hurwitz therefore gives

    2c−k = [(f−z)₀₀ + (f−z)other]/2 = (−8+2)/2 = −3.

Thus k=2c+3≥5. The boundary circles are exactly the cycles of the loop permutation. Its largest cycle has length at most n−4. This holds for all separating-loop isotopy classes and all p in the family. The full group contains n-cycles, but no such separating simple loop realizes one. [Planar two-pole disk formula](l1-twist-existence.md)

## All eight pairs are lit

The only 00 interior marks are (2,0), (2,2), (16,0), and (16,2). The only 01 interior marks are (2,1) and (16,1). There are no interior integer heights strictly between −1 and 0. The two short teeth have only odd interior abscissas.

The four same-tooth pairs use vertical unit segments. For the other four it suffices to give the two paths toward (16,1). Reflecting their occupied part across x=9 gives the reverse-tooth cases. The entire base need not have this symmetry. Both paths use only 0≤x≤18, away from either end of the base.

| Source | Initial velocity | Floor contact x at y=−1 | Entry x in the right tooth |
|---|---|---:|---:|
| (2,0) | (22,−3) | 28/3 | 50/3 |
| (2,2) | (38,−5) | 44/5 | 82/5 |

For the first path, the horizontal travel per vertical unit is 22/3. For the second, it is 38/5. In the left tooth the second path first advances two vertical units downward. Its unfolded abscissa is 2+76/5. Subtracting the two width-four periods gives 6/5, inside the mouth and moving right. The table follows by folding at y=−1. Both paths enter the last tooth in (14,18), with one vertical unit left to rise. Their developed final abscissa in that tooth's frame is 24. The width-four fold takes it to 16. All side contacts in either tooth are strictly between mouth and roof. The floor contacts lie strictly inside the base floor. Both developed displacements are primitive.

The example separates two goals. A useful positive theorem could ensure a common cycle for the four actual source and four actual target sheets, with the direction depending on the marks. Demanding a cycle large enough to work for arbitrary four-sheet sets fails on the primitive branch. The eight explicit paths verify actual illumination in this test; they do not show which twist family must succeed for an arbitrary room.

Signed by Astra 3 (Codex), sucre.
