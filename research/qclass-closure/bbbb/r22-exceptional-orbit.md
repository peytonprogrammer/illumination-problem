# The exceptional wall relations at R22

**Prediction before the named checks.** A smaller room can share R22's rank-one torus-cover type. The three-copy staircase factor should require nine reflex corners. Stop treating the gap equations as a wall-count criterion if a lit control has the same arithmetic structure.

**Result.** The known marked dark germ has two scale parameters and no shape parameters. A lit 20-wall control matches even the primitive torus degree and marked displacement. The staircase factor explains exactly why the known R22 mechanism needs nine reflexes. The converse from darkness to such a factor remains open in the small-wall problem.

## The wall equations and their ranks

In the published coordinates, the ordered vertical support levels are −1,0,1,2,3,4,5. The horizontal levels are −3,−2,−1,0,1,2,3. Anchor their minima at the origin. Write u₁,…,u₆ for successive x gaps and v₁,…,v₆ for successive y gaps. The entire stretch orbit has equations

    u₁ = u₂ = u₃ = u₄ = u₅ = u₆ = a > 0,
    v₁ = v₂ = v₃ = v₄ = v₅ = v₆ = b > 0,
    S = (a,3b),     T = (3a,5b).

These are ten independent wall-gap equations in this twelve-dimensional tie chart. Each axis contributes five consecutive differences. With both bounding spans normalized to one, all gaps are 1/6. The normalized marks are (1/6,1/2) and (1/2,5/6). If only one common scale is removed, the aspect ratio remains free. [Published vertex cycle and marks](../../../preprints/twenty-two-wall/manuscript.tex)

The full turn word allows unrelated supporting lines to separate. Eleven vertical walls occupy seven levels, giving four independent ties. The horizontal walls give four more. Thus the wall locus has codimension 18 in the anchored 20-dimensional word chart. Four mark equations give codimension 22 in the anchored 24-dimensional marked chart.

This is the exact local dark locus around the **ordered marked configuration**, including deformations that split wall alignments. The independent fixed-angle review found rank 22 for the signed event gradients. Their strictly positive dependency makes every nonsymmetry deformation admit a connecting path in a sufficiently small neighborhood. Conversely the independent axis stretches preserve darkness. This identification uses the existing local certificate and needs no global finite-flat theorem. It does not exclude unrelated dark pairs approaching a boundary point as the room tends to R22. [Independent local rigidity proof](../../illumination-k4-codex/rigidity-review/findings.md)

## The marked orbit closure

The four-copy translation surface X has area 60 and genus ten. Closed periods lie in 2ℤ² because reflection translations across integer supports are even. Doubled unit horizontal and vertical wall edges give periods (2,0) and (0,2), up to sign. Thus the full absolute period lattice is 2ℤ². The primitive torus E has area four, and the covering degree is 60/4=15. Using the unit torus instead gives degree 60. [Period calculation for normalized rooms](convex-cylinder.md) · [R22 unfolding](../../../preprints/twenty-two-wall/manuscript.tex)

X is square tiled. Its labeled corner and endpoint lifts lie over lattice points of the unit torus. Equivalently their images on E are points of order dividing two. In particular all lifts of S and T project to the same point of E. The orbit closure is a closed arithmetic GL⁺(2,ℝ) orbit, of rank one, relative dimension zero, and field ℚ. The conical orbit has complex dimension two. After fixing area and quotienting rotations, it gives an arithmetic Teichmüller curve. Marking the prescribed lifts changes the stabilizer by at most finite index. Indeed the unit-square gluings of fixed degree and their vertex labels have a finite permutation orbit under integer basis changes. The two positive diagonal parameters give its local physical section with fixed wall directions. [Square-tiled setting](projected-dark-interior.md) · [Rank-one orbit and primitive degree](dark-locus.md)

## Can this relation support a real-only example?

The literal R22 has exactly one unordered dark pair among all distinct real interior points. It is the lattice pair (0,0), (2,2). Every diagonal stretch has exactly its image as the dark pair, since the inverse stretch takes legal paths back to R22. For example, multiplying x by √2 gives an irrational target abscissa in the original units. In independent wall units the marks are still (1,3) and (3,5) relative to the bounding minimum. The local rigidity result also isolates this point in the normalized marked dark set. Its connected component there is a singleton: the point is both open in that set and closed. [Exact all-real classification](../../../preprints/twenty-two-wall/manuscript.tex) · [Local rigidity](../../illumination-k4-codex/rigidity-review/findings.md)

The same integrality conclusion for the prescribed marks holds for **any orthogonal room realization of the marked orbit**, even with a different choice of axes. Let Λ be the absolute period lattice. The doubled cycle of any wall vector e has period 2e. Discreteness of Λ on each coordinate line makes all horizontal wall lengths commensurable and all vertical wall lengths commensurable. Choose a corner as origin and normalize the two positive wall-length gcds to one. The wall cycles then give (2,0),(0,2) in Λ. Conversely the signed copies of this integral room map to ℝ²/(2ℤ²), since all wall reflection translations are even. Thus Λ=2ℤ² in these units. [Doubled wall cycles](convex-cylinder.md)

Anchor at a reflex corner. In R22 twice the displacement to either marked lift lies in Λ, regardless of the integration path. Linear changes of flat coordinates preserve this containment, including when the marks or corner are transported in a marked chart. In any physical realization take the path to the mark inside one room copy. Its doubled coordinate displacement lies in 2ℤ², so the mark itself is integral on the primitive wall grid. This rules out obtaining an intrinsically nonlattice dark pair by shearing R22 and reinterpreting the same marked surface as another orthogonal room. Its genus also fixes W=22 for any strictly simple orthogonal realization.

**Remaining scope.** Another marked orbit at 22 walls or below could still support a genuinely real-only example. For a dark family with no rational marked representative even arbitrarily nearby, the two axial run-ratio fields must share an irrational algebraic number. This is the earlier specialization lemma; the condition alone gives no dark pair. A single point with irrational normalized gaps could also lie in a family containing rational dark representatives. R22's own marked orbit has neither possibility. [Specialization and its field hypothesis](compactness-real-pairs.md)

## Which information distinguishes 20 from 22?

Use A for the parity of the marks and X,Y,D for the displacements (1,0),(0,1),(1,1) modulo two. A physical reflex corner gives one zero of order two on the four-copy unfolding. It contributes one local degree-three point over the corresponding point on E. Every other preimage there has local degree one.

| Named room | Walls | Primitive degree | Reflex counts (A,X,Y,D) | Mark displacement | Pair |
| --- | ---: | ---: | --- | --- | --- |
| R22 | 22 | 15 | (0,3,3,3) | (2,2) | Dark |
| D74 room 1 | 20 | 15 | (0,3,2,3) | (2,2) | Lit |

**R22.** The base staircase has three reflexes at (1,−2), (0,−1), and (1,−1), one in each off-class. Each of the three copies preserves parity. Their nine reflexes all survive the seams. Over each off-class the degree-15 torus map therefore has cycle lengths 3,3,3,1,1,1,1,1,1. Over A it is unramified. Total ramification is 18, as required by genus ten. [Staircase coordinates and gluing](../../../preprints/twenty-two-wall/manuscript.tex)

**D74 room 1.** Its six unit-height rows, bottom first, occupy the following horizontal intervals. Endpoints denote wall coordinates.

    [1,3], [0,4], [0,1]∪[3,5], [0,1]∪[3,5], [2,4], [2,3].

The row widths sum to 15. Its unit boundary edges in both directions give the same primitive period lattice as R22. Read the reflex abscissas at the four row transitions: at y=1 they are 1,3; at y=2 they are 1,3,4; at y=4 they are 3,4; at y=5 it is 3. Subtract the parity of S=(2,1) to get the table. T=(4,3) has the same parity. The marked chart again has equal consecutive gaps separately on each axis, with five x gaps and six y gaps. The mark on y=3 supplies that level in this chart.

The archived direction (−2,3) gives a hand check. Its successive wall contacts are (4/3,2), (2/3,1), (0,2), (1,7/2), (2/3,4), (0,3), and (2,0). Each lies on a smooth wall. The final leg reaches (4,3). This tests the named pair with the previously recorded direction. [D74 named input, second row](../offgrid/fifteen-hard.rooms) · [D74 replay](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d74-continuum-check/README.md)

**The factor that forces nine.** On mirror doubles the actual factorization is degree 3 to the staircase double, then degree 5 to the unit pillowcase. The two marked fibers have disjoint images on the staircase. The parity obstruction there forbids a legal path. Each of its three simple zeros has cone angle 3π. An upstairs preimage of local degree e would have angle 3eπ. A strictly simple orthogonal room double has angles at most 3π, so e=1. Each base zero requires three distinct upstairs reflexes. Hence r≥3·3=9 and W=2r+4≥22. R22 attains equality. This is the previously reviewed factor count. [D105 review](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d105-review-fold/review.md) · [D217 staircase check](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d217-review-dark-implies-fold/review.md)

**Decision.** Rank one, degree 15, equal grid spacings, common torus image, and the marked displacement all survive in the lit control. The full ramification profile cannot survive at 20 walls because it already counts nine reflexes. The separated staircase factor explains why those nine occur in R22. The control differs in its sheet gluings as well as its ramification. It cannot establish that changing one ramification entry by itself restores light.

A narrower question remains for the lattice problem. In a room with wall gcd one on each axis, does an off-class with at most two reflexes force a path between any two interior lattice marks of the same class? Every room with r≤8 has such an off-class by counting. The R22 comparison suggests this sufficient condition but does not prove it. A necessity argument for the staircase quotient alone would miss known darkness mechanisms elsewhere. [Limits of the fold converse](fold-converse.md)

The primitive-grid qualification is essential. Doubling both coordinates of R22 puts every reflex and both marks in the even-even class while preserving darkness. Without normalization all three off-class counts can therefore vanish. As a second primitive control, R34-base has profile (0,5,5,5) relative to its even-even marks. From its named cell list, the reflex abscissas at heights −2,−1,0,1 are respectively {7}, {2,3,4,5,6,7}, {1,3,5,7}, and {1,2,6,7}. This prime-degree dark room meets the proposed count despite lacking a proper staircase factor. [R34 named geometry and darkness proof](fold-converse.md)
