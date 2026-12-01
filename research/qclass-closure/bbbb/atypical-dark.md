# Marked orbit closures of R22 and D74 room 1

**Prediction before the calculation, 2026-11-30.** The shared degree-15 torus data gives the same dimension contribution in both rooms. Any distinguishing excess must come from the marks or from structure beyond the torus quotient.

**Stop condition.** Stop if the marked R22 orbit is typical inside its computed parent and the known staircase accounts for all excess. Test the marked contribution separately from any excess already present before marking.

**Result.** Marking R22 adds at least six complex dimensions of Baldi–Urbanik excess over its unmarked orbit with four freely moving labels. The elliptic torsion conditions contribute zero excess in both rooms. The six come from the marked positions on the known staircase cover. The calculation does not determine the full mixed monodromy of either room.

## Parents and dimension convention

Write X for the translation unfolding, J for its hyperelliptic involution, and O for its unmarked conical orbit. Both examples have primitive torus degree 15, rank one, and dim O = 2. R22 has genus 10. D74 room 1 has genus 9. Their respective pairs are dark and lit. [Named rooms, period lattices, and D74 witness](r22-exceptional-orbit.md)

On the quadratic sphere, retain the four distinct labels S+, S−, T+, T−. On X, choose one lift of each on a finite labeling cover. Adjoining its J-partner adds no freedom. Use a Weierstrass corner as the Abel–Jacobi origin. All corner differences are already 2-torsion.

Use the same parent construction for both rooms. Over O allow the four labels to move independently on X, keeping them distinct and away from the forbidden points. Call this free marking F and call the prescribed marked orbit N. Then dim F = 6 and dim N = 2. Indeed the marked points lie over torsion of bounded order on the primitive elliptic quotient. Choosing their sheets gives a finite cover of O.

For an inclusion A in B, write the excess as

    δ(B,A) = dim E[B] − dim E[A] − (dim B − dim A).

Here E uses the smallest weakly special locus of the full relative Jacobian and the eigenform condition. Using only equations for torsion on the elliptic quotient can underestimate δ. The formula also gives additivity for nested loci. [Baldi and Urbanik, Definition 6.2 and Remark 6.3](https://arxiv.org/pdf/2406.16628#page=33)

## The marking calculation

The enlarged envelope E[F] has four additional Jacobian coordinates over E[O], of total dimension 4g. Each freely moving point traces loops spanning the full first homology of X. The four coordinates vary independently. Write b for the dimension added by E[N] over E[O]. Forgetting the marks projects this envelope onto the unmarked one. The eigenform line stays the same. Thus the marking adds exactly 4g − 4 − b to the excess. Equivalently, this is δ(F,N).

The projection to the primitive elliptic curve fixes each label's image up to a finite torsion choice. This cuts four dimensions from the Jacobian coordinates. It also cuts four dimensions from F, since the covering has finite fibers. The elliptic conditions alone therefore give excess 4 − 4 = 0 in both rooms.

**R22 has additional marked equations.** Its degree-three translation cover f maps X to the genus-four unfolding Y of the five-square staircase. Both mirror labels of S map to the same point on the quadratic staircase, since S folds to a smooth wall point. The same holds for T. Choose the lifts on X so each pair has equal images on Y. This choice is possible since the orientation involutions commute with f. The translation cover and these equalities persist throughout the marked orbit. [Folding map and endpoint fibers](../../../preprints/twenty-two-wall/manuscript.tex) · [Translation cover](rim-quotient.md)

Let u₁,u₂,v₁,v₂ be the four Abel–Jacobi coordinates. The two exact equations are

    f_*(u₁ − u₂) = 0,     f_*(v₁ − v₂) = 0  in Jac(Y).

The norm f_* is surjective because its composite with pullback is multiplication by three. These equations involve disjoint pairs, so together they cut eight Jacobian dimensions. Two of those eight already occur among the four elliptic conditions, one elliptic difference per pair. Equivalently, on the kernel of the elliptic projection the norm still surjects onto the three-dimensional connected kernel of Jac(Y) → E, up to isogeny. The cover gives a homomorphism of Jacobian families after finite labeling. Its kernel equations are therefore weakly special constraints. This gives **six additional dimensions** and b ≤ 30.

| Complex dimension or excess | R22, dark | D74 room 1, lit |
| --- | ---: | ---: |
| Unmarked orbit → prescribed marked orbit | 2 → 2 | 2 → 2 |
| New Jacobian coordinates in the free envelope | 40 | 36 |
| Maximum b after the shared elliptic constraints | 36 | 32 |
| Upper bound on b from the named covers | 30 | 32 |
| Actual marking excess δ(F,N) | 36 − b ≥ 6 | 32 − b ≥ 0 |

D74 cannot carry R22's degree-three cover of a genus-four curve. Riemann–Hurwitz would require 16 ≥ 3 × 6. Its lit witness does not prove that b attains 32. Other Jacobian factors or Abel–Jacobi relations could lower b. The two columns establish different certified bounds, without establishing a strict ordering of the actual excesses.

## The parent retaining the staircase coincidences

For R22, one intermediate excess can be computed exactly. Within F, let P impose equal staircase images for each pair of distinct lifts. A pair ranges over the curve C of ordered distinct points in one degree-three fiber. Thus each pair contributes one parameter and dim P = 4.

The staircase cover has monodromy S₃. On the quadratic spheres its four simple branch values are the distinct convex images of the four seam endpoints. The cover is connected, and the transpositions therefore generate S₃. Its sign double cover branches at these four values. The orientation double of the staircase branches at all ten corners. The two double covers differ, so base change to the orientation double preserves S₃. The translation cover is unramified by Riemann–Hurwitz. Consequently C is its connected S₃ Galois closure. In particular P is a connected finite cover of the free two-point marking of the staircase over O, after removing the diagonals and forbidden points.

Let π₁ and π₂ send C to its two chosen sheets on X. On C the two pullbacks of holomorphic one-forms from X intersect in exactly the pullback from Y. Indeed their images are the invariants of two distinct sheet stabilizers, and these transpositions generate S₃. The intersection has dimension four. Therefore (π₁,π₂) induces a Jacobian image of dimension 10 + 10 − 4 = 16. This equals the dimension of the kernel of the norm-difference equation on Jac(X)². Moving one pair fills that kernel up to translation in its weakly special envelope. The two pairs move independently. Hence E[P] adds exactly 32 Jacobian dimensions over E[O]. The norm equations give the upper bound, and the fiber calculation attains it.

The successive excesses are therefore

    δ(F,P) = (40 − 32) − (6 − 4) = 6,
    δ(P,N) = (32 − b) − (4 − 2) = 30 − b.

The elliptic conditions still available in P are one independent torsion condition per common staircase image. Both have the expected codimension one. R22 is typical in P **if and only if b = 30**. Finite choices of sheets establish dim N = 2, but do not establish that equality for the mixed Jacobian envelope.

## What was already present before marking?

For the unmarked comparison, take the full quadratic sphere locus with the same labeled singularity types as the room. Its complex dimension is 2g. Its underlying hyperelliptic curves vary over all branch configurations. The absolute monodromy is Zariski dense in the symplectic group: adjacent branch collisions give transvections in a chain of vanishing cycles spanning first homology. Labeling the corners only replaces these twists by powers. The ambient eigenform bundle has rank g, and the fixed Weierstrass sections add no Jacobian dimension.

Write s for the dimension of the smallest weakly special locus of the unmarked Jacobians of O. Then dim E[O] = s + 1, since its eigenforms lie on the elliptic line. The unmarked excess in the sphere locus is consequently

    (g(g+1)/2 + g) − (s+1) − (2g−2) = 1 + g(g−1)/2 − s.

The elliptic splitting alone allows s = 1 + g(g−1)/2. It contributes zero unmarked excess in both rooms. In R22 the staircase refines the complementary nine-dimensional abelian variety into factors of dimensions three and six, up to isogeny. Hence s ≤ 1 + 6 + 21 = 28, giving unmarked excess at least 18. D74 gives s ≤ 1 + 36 = 37 and unmarked excess at least zero. Proving equality in either bound would require the corresponding weakly special hull. The marked increment in the table cancels s exactly.

## Decision and effectivity

R22 passes the positive-excess test **relative to F**. Its certified marked increment depends on where the marks land on the staircase. The unmarked splitting alone permits four free labels. If a smaller parent already imposes both staircase coincidences, the six-dimensional certificate is spent. Establishing typicality there requires the remaining mixed hull. The named data prove neither that typicality nor that the staircase accounts for all excess.

**Conjecture tested, k = 1.** Every four-label dark branch N arising from distinct interior points of a strictly simple axial lattice room with at most 20 walls satisfies δ(F,N) ≥ 1. Here F allows four free labels over the unmarked orbit closure of the branch. R22 verifies the inequality for one example outside the wall bound. The test supplies no positive lower bound for a dark branch lacking a staircase factor.

**Algorithmic output.** Theorems 1.6 and 10.10 give an algorithm that computes algebraic loci for maximal atypical orbit closures in a supplied Abelian stratum. Section 10.2.4 constructs them by algebraic operations. This is more than an existence theorem. For Q(1³,−1⁷), the orientation cover has type H(2,2,2), with regular labels added as required. A list for that ambient Abelian stratum need not list every marked dark orbit inside the quadratic locus. The conjecture compares N with a parent F that itself depends on its unknown unmarked orbit closure. It supplies neither maximality in the input stratum nor a method for recovering every candidate inside the listed parents. No list of dark gap equations or d187 area cutoff follows from this test. [Baldi and Urbanik, Theorem 10.10 and algorithm](https://arxiv.org/pdf/2406.16628#page=54) · [D187 height requirement](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d187-review-chartdescent/review.md)

**Stop after the named comparison.** An avoidable expense would be running the ambient classification before establishing which parent must list the dark branch. The surprise is the exact excess of six for the staircase coincidences themselves. Darkness has supplied no independent equation in the smaller parent. Whether its remaining excess vanishes is undecided.

## R34-base marking test

**Prediction before calculation.** I expect the primitive elliptic quotient alone to give zero excess. My working prediction is zero total marked excess unless the four lifted endpoints satisfy an additional relation in the complementary Jacobian.

**Decision rule.** Zero total excess closes the unrestricted implication. A certified positive lower bound passes the named test. Keep the four-label parent used for R22.

**Result, 2026-11-30. R34-base has marked excess zero.** Its four labels fill all 60 permitted complex dimensions of the mixed Jacobian fiber. The orbit is typical relative to the four-label parent F, although the pair is dark. The proof computes the missing fiber dimension; primality alone places no lower bound on it.

### The two dimensions to compute

The room has 15 reflex corners and 19 convex corners. Its hyperelliptic orientation double X has genus 16 and lies in H(2¹⁵) before regular marking. Let π be its primitive degree-19 map to the elliptic curve E. Choose the convex corner (0,0) as origin w. The four chosen lifts of S=(2,0) and T=(6,0) all map to π(w). The free parent has dimension six and the prescribed marked orbit has dimension two, as in the R22 calculation. The free Jacobian fiber has dimension 4 × 16 = 64. The four elliptic equations leave at most 60. [D217, R34 geometry and darkness proof](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d217-review-dark-implies-fold/review.md)

Use rational homology. Let P consist of w and the four lifts, V = H₁(X,P), B = H̃₀(P), and C = ker(the pushforward H₁(X) → H₁(E)). Thus V has dimension 36, B has dimension four, and C has dimension 30. The exact sequence for V has subspace H₁(X) and quotient B. The map of pairs to (E,{π(w)}) also gives V → H₁(E). Labeling the five points makes B a trivial local system.

### A fixed set of monodromy matrices

Use the two axes and the 15 directions already recorded for the individual reflex corners. Include their axial mirror images and identify opposite directions. This gives 30 prescribed unoriented directions. For each, one cylinder multitwist gives a matrix on V. These are loops in the marked orbit after a finite power. No direction selection depends on a rank test. [Archived directions](r34-private-blockers.md) · [Reproducible calculation](atypical-r34-homology.py)

For each primitive direction (u,v), cut the unit torus along the parallel through the grid vertex. Its open cylinder lifts to strips on the 76-square unfolding. A strip winding ℓ times around the base has waist c. A shear by a common multiple L of the winding numbers twists that strip L/ℓ times and fixes its boundaries. On row cycles a, the multitwist minus the identity, divided by L, therefore acts as

    D(a) = Σ (a · c)c / ℓ.

A simultaneous reversal of the twist convention changes only the overall sign. Each matrix satisfies D² = 0. Thus every unipotent twist belongs to the connected algebraic monodromy group, including after finite changes of marking.

The checker forms V from oriented square edges, relative cycles, and square-face boundaries. It computes c by lifting the ordered crossings of a translated base waist. Signed crossings with the same waist give the intersection numbers. As checks, every face pairs to zero, every waist is a cycle, and every D preserves C. On torus coordinates, each D induces the shear a ↦ det(a,(u,v))(u,v).

| Exact linear system | Modulo 1009 | Modulo 1013 |
| --- | ---: | ---: |
| Dimension of the joint fixed space in V | 0 | 0 |
| Dimension of endomorphisms of C commuting with every prescribed twist | 1 | 1 |

The rank checks certify characteristic-zero statements. The cell complex gives integral lattices, and all winding denominators are at most 76. The absolute and relative dimensions and the two torus-coordinate ranks survive both reductions. Row reduction therefore computes the reductions of the rational homology operators in local integral bases. Reduction can increase kernel dimension. Zero is already minimal for the fixed space, and the identity spans a one-dimensional subspace of the commutant in every characteristic.

### Why these ranks give the full fiber

Let G be connected algebraic monodromy on V, and let K be the kernel of its action on H₁(X). The quotient G/K is reductive by semisimplicity of the polarizable absolute variation on the algebraic orbit curve. It acts semisimply on C over the algebraic closure. The computed scalar commutant forces C to be absolutely irreducible: a nontrivial decomposition would give a nonscalar commuting projection.

An element of K fixes the absolute subspace and the labeled quotient B. Its translation part is a map B → C, since V → H₁(E) is equivariant. These translations form a vector group. As a submodule of C ⊗ B*, K must equal C ⊗ L for a subspace L of B*. This uses irreducibility, scalar endomorphisms, and the trivial action on B.

If L were proper, some nonzero b in B would annihilate L. Then K would fix the inverse image of the line spanned by b pointwise. On that subrepresentation the action factors through the reductive quotient. Complete reducibility would give a G-fixed lift of b in V. The joint fixed-space calculation excludes even one such lift. Hence K = Hom(B,C), of rational dimension 4 × 30 = 120.

In the mixed Jacobian, translations by the real homology of C fill the corresponding 15-dimensional complex abelian factor. The four independent copies in K therefore give a fiber of complex dimension at least 60 in the weakly special envelope. The elliptic equations give the matching upper bound. Corner labels contribute no extra fiber because their differences from w are Weierstrass 2-torsion. [Baldi and Urbanik, Remark 6.1 and the monodromy domain in §6.2.1](https://arxiv.org/pdf/2406.16628#page=32)

    δ(F,N) = (64 − 60) − (6 − 2) = 0.

**Route close.** R34 refutes the unrestricted implication from darkness to positive marking excess. The example has 34 walls. The wall-restricted version is also closed as a research route. No evidence from this test supports a different marking criterion below 20 walls. The calculation decides typicality in F only. An avoidable expense would be computing D74's total excess after this result. The surprise was that the archived corner directions already certify full translation monodromy on the complementary Jacobian.
