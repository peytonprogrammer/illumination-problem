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
