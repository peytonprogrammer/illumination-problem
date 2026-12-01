SOUND WITH GAPS

# D267: review of l1-pointed-chart-map.md (the pointed chart map, d132 gap 2)

Date: 2026-11-30. Reviewer: independent referee, reading and hand checks only. No scripts and no computations over rooms, directions, or parameters.

Reviewed file: `snapshot-l1-pointed-chart-map.md` in this directory, SHA-1 `98dd28abee8681df25a8eebb4c49be94a56051ce`. It is byte-identical to the live copy `qclass-closure/bbbb/l1-pointed-chart-map.md` at review time. Neither file was edited. Line numbers below refer to the snapshot ("note:N").

Context read: `d132-review-paramorb/review.md`, `d134-review-markalg/review.md`, `d186-review-crossing/review.md:125-130,258-266`, `d266-review-lemma-d/review.md`, live `qclass-closure/bbbb/parametric-orbits.md`, live `qclass-closure/bbbb/marked-algebraicity.md`, and the d134 snapshot `d95-review-queue/snapshots/marked-algebraicity.2026-11-21-2230.md`.

Sources fetched (abstract or page only): arXiv 1604.08834 (Bainbridge, Chen, Gendron, Grushevsky, Möller, "Compactification of strata of abelian differentials") and Stacks tag 0D4Y. Cluckers–Miller Theorem 1.3 was checked from the primary source in d132 and is not re-fetched here.

## Summary

The note does what d132 gap 2 asks, for axial rooms. The algebraic family, the order computation, the map to the labelled Hodge-bundle stratum, the semialgebraic real restriction, the identification with physical darkness, and the definable coordinate change all check by hand. I found no mathematical error. The gaps are low: compressed standard steps, two loose citations, and implicit normalizations. The note doesn't cover the 45° extension. The finite-flat theorem still depends on an unreviewed revision of `marked-algebraicity.md` (d134 gap 1) and on the one-sentence marked EMM citation.

Correction to the brief: the d266 dependency summary is finding 3 (`d266-review-lemma-d/review.md:105-128`), not finding 4. Finding 4 there covers the named controls.

## Findings

### 1. The map exists with the stated domain (check 1)

**Verdict: yes.**

- d132 gap 2 (`d132-review-paramorb/review.md:84`) asks for four things: the algebraic structure on the labelled stratum, the family over the root-choice cover, its morphism, agreement with the gap-1 structure, and semialgebraicity of the pullback on the real locus with conjugate arguments. The note supplies all four (note:9-21). Finding 3 covers the agreement question.
- **Domain.** The algebraic base (note:9) needs only distinct complex prevertices and arguments, with c and the discriminant inverted. The weak-order cell enters only at the last step, when the definable graph is restricted to C and projected (note:29). So the construction is uniform over every cell, including cells where mark and wall coordinates coincide. The note says why at note:25: equal x or equal y coordinates in the room don't make two conformal arguments equal. This is correct. Equal arguments would need equal points.
- The discriminant condition on the real locus requires s ≠ t, which is the "distinct interior marks" condition of d132's cells (`parametric-orbits.md:7`). The conditions s ≠ s̄ and s ≠ t̄ hold automatically for upper-half-plane arguments.
- r = 0 (note:5): a rectangle is convex and the chord from S to T meets no corner, so D is empty. Correct.

### 2. The algebraic family and orders check by hand (check 2, first part)

- **Counts.** g = r + 1, and r reflex plus r + 4 convex corners give 2r + 4 = 2g + 2 prevertices (note:9). Riemann–Hurwitz gives genus g for the double cover branched at 2g + 2 points (note:11).
- **Base.** η_j² = F(ξ_j) with F(ξ_j) a unit, so each η_j is a unit and S is finite étale of degree 16 over the base (note:9). Correct.
- **Gluing and smoothness.** V² = u^(2g+2) F(1/u) = ∏(1 − a_i u), so the gluing at note:11 is right. The Jacobian of v² − F(z) vanishes only where v = F = F′ = 0, which simple roots exclude. At u = 0, V = ±1 and 2V is a unit. The family is finite locally free of rank 2 over the relative projective line, hence proper and flat. Correct.
- **Orders of ω = c v dz / B** (note:13). At a reflex prevertex, dz = 2v dv / F′ and B is a unit, so the order is 2. At a convex prevertex, ω = 2c (F/B) dv / F′ and F/B is the reflex product, a unit there, so the order is 0. At infinity: v = V u^(−(r+2)), dz = −u^(−2) du, B = u^(−(r+4)) ∏(1 − a_i u), so ω = −cV du / ∏(1 − a_i u), order 0. Total 2r = 2g − 2. All correct.
- **Endpoint sections.** At (ξ_j, ±η_j), v ≠ 0 and B(ξ_j) ≠ 0, so ω is regular and nonzero. The two lifts are disjoint because η_j is a unit.
- **Labels** (note:17). Each test keeps 2r + 4 corner sections and 2 endpoint sections: r of order two and r + 6 regular. The target is H(2^r, 0^(r+6)), as in d132.
- **Sign changes** (note:21). η_1 ↦ −η_1 is an automorphism of S over the base that swaps the sections (s, η_1) and (s, −η_1). It permutes the 16 tests, so Z is invariant and eliminating η by projection is valid.

### 3. The stratum map and agreement with d134 (check 2, third part)

- The Hodge-bundle presentation at note:19 is standard. The stratum is the locus in the total space of π_*Ω¹ over M_{g,2r+6}, minus the zero section, where ω vanishes on the length-two subscheme at each reflex section. The degree count 2g − 2 = 2r forces exact order 2 there and nonvanishing at the other r + 6 sections. Correct.
- **Agreement with d134.** This was the open point in d186 (`d186-review-crossing/review.md:129-130,264-266`). The note matches objects and isomorphisms (note:19). Here's a stronger fact that the note can cite. An isomorphism φ of (C, ω, labels) satisfies φ*ω = ω and fixes a regular labelled point p. Near p, ω = dz, so φ is a translation fixing p, hence the identity near p, hence the identity. The labelled stratum has r + 6 ≥ 7 regular labels, so its inertia is trivial. The stack is an algebraic space, it is its own coarse space, and its ℂ-points are the isomorphism classes. d134's live text builds A as the coarse space of "the marked moduli stack" via the coarse universal property (`marked-algebraicity.md:9`). Any two such coarse spaces of the same moduli functor are uniquely isomorphic. So the note's target is d134's A. If d134's A forgets zero labels, compose with the finite forgetful map. Darkness doesn't depend on zero labels, so E pulls back correctly either way.
- With E Zariski closed in A (`marked-algebraicity.md:3`), each pullback is Zariski closed in the affine S. Z is the intersection of 16 such sets (note:21). Realification and the real conditions (a_i real and ordered, Im ξ_1 > 0, ξ_2 = conj(ξ_1), and the same for ξ_3, ξ_4) give a real algebraic set cut by polynomial inequalities. Projecting out η is Tarski–Seidenberg. **The prevertex test is semialgebraic, with real parameters.** Correct.
- **Intersection logic.** A pair is lit if and only if one fixed source lift connects to some target lift. Every source lift is equivalent under the deck symmetries. So "dark" equals the intersection of all 16 tests, as stated.

### 4. Agreement with physical darkness (note:25-27)

- On the upper half-plane with the branch v = ∏(z − a_i)^(1/2), c v / B = c ∏(z − a_i)^(ε_i/2) = f′. Checked.
- f′² dz² = c² ∏_{I₊}(z − a)/∏_{I₋}(z − a) dz² = c² F/B² dz². Checked.
- Edge through infinity: for x → −∞, the phase of ∏(x − a_i)^(ε_i/2) is e^(iπΣε_i/2) = e^(iπ(r − (r+4))/2) = e^(−2πi) = 1. So both rays have the same direction, and f′ ~ c x^(−2) makes f continuous at ∞. Checked.
- The four sheets (upper or lower half-plane, sign of v) develop to P, −P, and the two axis reflections of P. That is the four-copy unfolding, which d132 also accepted (`d132-review-paramorb/review.md:36`). Corners have one lift each. Each interior mark has four lifts: (s, ±η_1) and (s̄, ±η_2).
- The tangency argument at note:27 is correct. A segment that contains a nondegenerate piece of a seam lies on the seam line. Backward continuation then reaches the start (impossible: interior points don't lift to seams) or a corner lift (forbidden).
- Truncation at early endpoint hits and forgetting the six unused endpoint lifts match d132's convention (`d132-review-paramorb/review.md:44-52`).

### 5. Definability of the coordinate map (check 2, first and second parts)

- **Which structure.** d132 uses ℝ_an,exp (`parametric-orbits.md:21`). The note claims semialgebraicity only for the prevertex test and ℝ_an,exp definability for the coordinate change (note:5, note:29 last sentence). The note doesn't assert that the period integrals are semialgebraic. This matches d132.
- **Integrands.** On the segment γ(τ) = i + τ(p − i), each factor γ(τ) − a_k lies in the open upper half-plane for τ < 1. The closed-upper-half-plane square root is semialgebraic (its graph is w² = z, Re w ≥ 0, Im w ≥ 0). The only singular factor is k = j at τ = 1, with |γ − a_j|^(−1/2) = ((1 − τ)|i − a_j|)^(−1/2). It is integrable. Segments to s and t meet no prevertex. Correct.
- **Cluckers–Miller.** Semialgebraic sets and functions are globally subanalytic, including on unbounded parameter domains. Theorem 1.3 gives constructible parametric integrals, which are ℝ_an,exp-definable. This step was checked against the source in d132 (`d132-review-paramorb/review.md:37`). It applies as used.
- **Converse.** On each interval (a_k, a_(k+1)), arg f′ is constant and |f′| > 0. If the vertex images equal the prescribed vertices, each interval maps monotonically onto its edge. The boundary map is then a homeomorphism onto the Jordan curve ∂P with the right orientation. The argument principle on the disk gives a conformal bijection. Correct.
- **Projection.** The dark set on C is the projection of {(params, coords) : coords = Φ(params), boundary = prescribed polygon in C, params ∈ Z_ℝ}. Darkness depends only on the room and marks, so the existential projection over the Möbius fibers is exact. D is definable in ℝ_an,exp.
- **c.** The note doesn't restrict arg c. It doesn't need to: the polygon constraint in the graph forces arg c into (π/2)ℤ for physical tuples, and E is invariant under rotation.

### 6. Steps asserted without proof (check 3)

The note is a proof, not a sketch. Its standard steps are compressed. None of the following is wrong, but each is asserted rather than proved:

1. **note:19, "smooth proper base change for the Hodge bundle".** The right tool is cohomology and base change: h⁰(Ω¹) = g is constant on fibers, so π_*Ω¹ is locally free and commutes with base change. Wrong name, right fact. Low.
2. **note:19, existence of the labelled Hodge-bundle stratum and its coarse space.** Stacks 0D4Y is the general algebraic stack of curves (Section 99.15), not M_{g,n} or its coarse space. 1604.08834 works in the projectivized Hodge bundle over the Deligne–Mumford compactification, not the nonprojectivized open stratum. Both are adequate as background, but neither states the exact object used. The trivial-inertia remark in finding 3 makes the coarse-space step unnecessary. Low.
3. **note:19, "This is the downstairs stratum in d134".** Asserted by matching objects. It is true by the coarse universal property and trivial inertia (finding 3), but the note should say so. Low.
4. **note:25, the identification of the fiber with the four-copy unfolding as a labelled translation surface.** It takes seven compressed sentences and doesn't say which section corresponds to which physical sheet. That doesn't matter because all 16 pairs are intersected. Low.
5. **note:25 and note:29, the choice of edge carrying the preimage of ∞.** It must be one fixed labelled edge across the cell, so that the prevertex ordering is fixed. This is implicit in "labelled cyclic order". Low.
6. **note:29, Schwarz–Christoffel uniformization with ∞ at an edge interior point.** This is standard. It is d132 gap 5 (low), which the live `parametric-orbits.md:19` already handles by Möbius reparametrization.
7. **Unstated, inherited: the analytification of the algebraic stratum carries the period-coordinate complex structure** in which EMM and E are defined. This is standard and Filip's theorem already presupposes it. Neither this note nor d134 cites it. Low.
8. **note:31 overstates slightly.** It says d134 is used but doesn't record that d134 has open medium gaps, or that the live `marked-algebraicity.md` revision addressing them is unreviewed. Low.

### 7. How d134 is used, and whether its gaps matter (check 2, third part)

- The note uses exactly one output of d134: for the labelled pair, E is Zariski closed in A (note:21). d132 gap 1 is closed by that output.
- **d134 gap 1 (medium), algebraicity of T, p and q,** is load-bearing. Without it, "E algebraic" fails, and so does Z. The live `marked-algebraicity.md` (mtime 2026-11-21 14:14) differs from the reviewed snapshot (`d95-review-queue/snapshots/marked-algebraicity.2026-11-21-2230.md`). It adds a descent paragraph (`marked-algebraicity.md:9`), the finite-inertia step (`:11`), and the SGA 1 citation (`:13`). On my reading, the descent paragraph is the standard argument: root classes form a finite étale torsor, local cubic covers, and morphisms into an algebraic space descend as an étale sheaf. I saw nothing wrong with it. This is a guess from a partial read, not a review. Trivial inertia (finding 3) also makes its "finite level chart" step unnecessary for A.
- **d134 gap 2 (medium), the application overstatement,** is fixed in the live revision (`marked-algebraicity.md:15`). It doesn't affect this note.
- **d134 gap 3 (low), marked EMM rests on one sentence in LMW,** is load-bearing twice: for d134 and for d132's local linearity. It is a published remark without proof. The field uses it routinely (Apisa–Wright 1708.03411 and 2011.08807 §1.3, per d134).
- d134 gaps 4 to 7 are expository and appear addressed in the live revision. They don't affect this note.

### 8. Scope: the 45° extension is not covered

The note treats axial rooms only (b = 2). The mixed-wall finite-flat theorem (`parametric-orbits.md:62-70`, d135) uses the quartic root cover. Its classifying map is still the short paragraph at `parametric-orbits.md:74-78`, which d135 and RESULTS call a sketch (`d70-writeup/RESULTS.md:1188`). The orders, the 64 lift pairs, and normalization at non-coprime exponents need the same treatment as note:9-21. The 45° result stays conditional.

## Recommended edits to the note (all low)

1. Replace "smooth proper base change" with cohomology and base change (note:19).
2. Add the trivial-inertia sentence. Cite it as the reason the coarse map and d134's A agree (note:19).
3. Fix the edge carrying ∞ as one labelled edge for the whole cell (note:25).
4. In note:31, record that d134's medium gap 1 is addressed only in an unreviewed revision, and that the result is axial only.
5. Cite the period-coordinate structure on the analytified stratum, or state it as a standard input.

## Finite-flat theorem status after this review

Axial rooms, distinct interior marks, `parametric-orbits.md` §1-3:

1. **d132 gap 1 (Filip for marked strata): closed** by d134, subject to item 4 below.
2. **d132 gap 2 (classifying map, semialgebraic pullback): closed** by this note, with the low gaps in finding 6.
3. **d132 gaps 3 to 6 (low):** addressed in the live `parametric-orbits.md:9,19,72`. Those revisions are unreviewed, but none is load-bearing.
4. **Open, load-bearing: d134 gap 1.** The live `marked-algebraicity.md` revision (`:9,11,13`) needs a short independent review. My partial read found no error. That is a guess, not a review.
5. **External, load-bearing: marked EMM** (EMM Theorem 2.2 with regular marks). The only explicit source is LMW §2.2's one-sentence remark. The project should treat it as an accepted published input and label it as such.
6. **External, checked:** Filip Theorem 5.4, Cluckers–Miller Theorem 1.3, o-minimality of ℝ_an,exp, and the Schwarz–Christoffel theorem.
7. **Not covered:** the 45° extension (finding 8), which stays conditional on its own classifying map.
8. **Unchanged:** the theorem is existence only. It gives no number of flats, no equations, and no height bound. It doesn't change the W ≤ 20 estimate.

**Downstream.** Bounded denominators and d266 claim (B) (dark rooms lie on finitely many proper affine subspaces per gap chart) now depend only on items 4 and 5. Once item 4 passes review, they are unconditional modulo the published marked-EMM remark.
