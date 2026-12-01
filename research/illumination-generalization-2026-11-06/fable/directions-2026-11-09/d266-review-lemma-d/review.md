SOUND WITH GAPS

# D266: review of projected-dark-interior.md ("Lemma D for a full turn word")

Date: 2026-11-30. Reviewer: independent referee, reading and hand checks only. No scripts, no searches over rooms, directions, or parameters.

Reviewed file: `snapshot-projected-dark-interior.md` in this directory, SHA-1 `de9678ae8d09760dda3694d0fb2ae60a46e8316e`. It is byte-identical to the live copy `qclass-closure/bbbb/projected-dark-interior.md` at review time. Neither file was edited.

Primary sources, fetched from arXiv and read with `pdftotext`:

- Apisa and Wright, "Marked points on translation surfaces", arXiv 1708.03411v3 (27 Jan 2021). Cited below as AW.
- Wright, "The field of definition of affine invariant submanifolds", arXiv 1210.4806.
- Athreya, Eskin, and Zorich, arXiv 1212.1660, section 3.3.

## Summary

- Claim (A) is correct. Each step checks against the paper text, and corner deaths are handled correctly. But (A) isn't new to the project. It is d18 Theorem B (2026-11-10), which proves the same statement by the same chain and more. The note doesn't cite d18. d18 is logged as unreviewed, so this review is also the first independent check of that chain.
- Claim (B)'s projection argument is logically complete given the finite-flat theorem. The note states (B) without conditions, but the finite-flat theorem is still conditional: d132 gap 2 rests on `l1-pointed-chart-map.md`, which is unreviewed, and d134 has open medium gaps. So (B) must be labeled conditional.
- Named controls R22, D14, and D140 are consistent with the argument. Nothing in the proof implies R22 is lit.

## Findings

### 1. Genericity holds, including with the V4 structure (check 1)

**Verdict: correct.**

The setup in step 1 (snapshot line 21) checks by hand:

- Convex corners lift to regular points of X (4 · π/2 = 2π). Reflex corners lift to one cone point of angle 6π. So X lies in H(2^r), and g = r + 1.
- The doubled room lies in Q(1^r, −1^(r+4)). Its dimension is 2r + 2 = 2g, which matches the W − 2 free lengths.
- All singularities have odd order. So every singularity is a branch point, and H^1_−(X, Σ̂) = H^1(X).
- The edge cycle γ − Jγ has period 2∫_γ ω, as the note says.

Wright, Theorem 1.1 (p. 2): "The field of definition k(M) of an affine invariant submanifold M is a real number field of degree at most the genus." Wright defines k(M) as "the smallest subfield of R such that M can be defined in local period coordinates by linear equations with coefficients in this field" (p. 2).

Step 2 (line 22) reasons as follows:

1. Suppose the orbit closure M of X is a proper subset of Q̃.
2. Then some nonzero functional over k(M) ⊂ ℝ ∩ ℚ̄ vanishes on T(M) but not on T(Q̃). X's own period vector satisfies it, because M is homogeneous.
3. The room slice {horizontal periods real, vertical periods imaginary} is totally real of full dimension 2g. So the functional is nonzero on that slice.
4. Because the coefficients are real, the equation splits into a horizontal relation and a vertical relation. At least one of them is a nonzero algebraic linear relation among the lengths.

This is correct.

The V4 structure doesn't obstruct genericity:

- The reflections h and v are anti-holomorphic. They aren't translation automorphisms, so they give no translation quotient.
- J has derivative −I, so it gives the half-translation quotient X/J, which the argument expects.
- A translation automorphism would need a derivative +I symmetry. For example, the half-turn of a point-symmetric room composed with J (d140 review, line 55). Generic rooms have none.
- The rational-rank argument in step 3 (line 23) excludes every translation cover at once. Under the note's condition, the r + 1 horizontal and r + 1 vertical lengths are each ℚ-independent. They are also separated by real and imaginary parts. So the 2g periods of the edge-cycle basis have rational rank 2g. A cover X → Y with g(Y) = h pulls back absolute periods from H_1(Y; ℤ), which has rank 2h ≤ 2g − 2 when h < g. Hence there is no torus cover, Assumption 3.2 of AW holds, and X_min = X.

**The generic locus.** The note's sufficient condition is: the W − 2 free lengths are linearly independent over ℝ ∩ ℚ̄. Its complement is contained in countably many proper real hyperplanes, so it has Lebesgue measure zero in every unnormalized word chart. The gap chart differs from the length chart by an integral linear change of coordinates, so the same holds there.

The locus is dense with dense complement, and it isn't open. That is enough for "almost every" and for "empty interior". A weaker sufficient condition is d18's Condition G: each axis is separately independent over K (`d18-incommensurable/exploration.md:148`), together with d18 Proposition 2 (`:170`).

**Minor gaps:**

- Connectedness of the genus-0 stratum is used tacitly ("the full orientation-double locus"). It is true and standard, but it is cited nowhere.
- Step 4's Möbius argument (line 24) is correct. AW Remark 4.6 (p. 28) states the needed fact directly: "the only genus 0 stratum where every surface has an involution is Q(−1^4)." Cite it.

### 2. Apisa and Wright say what the note uses (check 2)

**Verdict: correct readings, correct hypotheses.**

**Theorem 1.4 (AW p. 4).** Quote: "Suppose Q is not Q(−1^4), Q(2, −1^2), or Q(2^2). If Q is not hyperelliptic, the only Q̃-periodic points are fixed points of the involution J. If Q is hyperelliptic, the only Q̃-periodic points are fixed points for J and fixed points for the hyperelliptic involution."

How the hypotheses apply:

- **Stratum.** Q(1^r, −1^(r+4)) with r ≥ 1 is none of the three exceptions.
- **Rank.** By AW Lemma 4.2 (p. 25), rk = 0 + (2r+4)/2 − 1 = r + 1 ≥ 2. Corollary 4.3 says the three exceptions are exactly the rank-1 strata.
- **Hyperellipticity.** "Hyperelliptic" refers to Q consisting of hyperelliptic surfaces, that is, the sphere base, not X. The note correctly separates this from X itself being hyperelliptic.
- **Periodicity.** Periodicity is relative to the full locus Q̃. It applies here because step 2 makes the orbit closure equal to Q̃.

So the conclusion holds: J fixes exactly the 2r + 4 corner lifts, and no lift of an interior point is periodic.

**Lemma 3.3 (AW p. 15).** Quote: "There is a quadratic differential (Q_min, q_min) with a degree 1 or 2 translation covering map (X_min, ω_min) → (Q_min, q_min) such that any translation covering map from (X, ω) to a quadratic differential is a factor of the composite map π_Qmin."

With X_min = X, the map X → X/J is a factor of π_Qmin. So deg π_Qmin ≥ 2. The lemma bounds the degree by 2, so Q_min = X/J. The note's reading (line 23) is correct. The uniqueness of J is also in AW's proof of the lemma: "(X_min, ω_min) has at most one involution negating ω_min."

**Theorem 3.6 (AW p. 16).** Quote: "If x1 and x2 are finitely blocked on (X, ω), then either they are both M-periodic points or zeros, where M is the orbit closure of (X, ω), or π_Qmin(x1) = π_Qmin(x2)."

The theorem has no rank hypothesis. The only standing hypothesis is Assumption 3.2 (AW p. 15): "(X, ω) is not a translation cover of a torus." Step 3 supplies it. The points x1 and x2 are arbitrary points on the given surface, not generic points. That is what the note needs, because the marks p and q can be special, such as rational points.

**Marked points versus periodic points.** The orbit closure of (X, p̃) projects densely onto M. So it is a 1-point marking over M. It is "M-periodic" only if it has dim M, and Theorem 1.4 then forces p̃ to be J-fixed. Interior lifts aren't J-fixed, so they aren't periodic.

Two lifts in the same copy map to distinct points of X/J (the doubled room) when p ≠ q. Both alternatives in Theorem 3.6 fail, so the lifts p̃ and q̃ are not finitely blocked.

**Illumination versus finite blocking.** The relation is one-directional, and the note uses the correct direction.

AW define finite blocking as follows: "all straight line paths between x1 and x2 may be blocked by a finite collection of points B" (p. 14). The proof of Lemma 3.7 (p. 17) shows that segments through zeros don't count: "a straight line segment from x1′ to x2′ not intersecting B′ or the zeros of ω′". For polygons, AW say: "the illumination problem … is the special case of the finite blocking problem when the blocking set is required to be empty" (p. 2).

A physical path from p to q is a segment on X from p̃ to some lift of q that avoids every corner lift. So:

- **Dark implies finitely blocked.** If (p, q) is dark, then p̃ and q̃ are blocked by B, the r + 4 regular convex-corner lifts. Reflex lifts are zeros and are excluded automatically. B is finite and disjoint from p̃ and q̃, because p and q are interior.
- **Not finitely blocked implies lit.** If p̃ and q̃ are not finitely blocked, then in particular B doesn't block them. So some segment avoids B and the zeros, and it projects to a corner-free billiard path.

The converse of the first implication fails. A lit pair can still be finitely blocked by some other finite set. Examples are (p̃, Jp̃) by AW Lemma 3.1, and every pair on a torus cover. The note never needs the converse.

The brief's hint says a pair can be dark without being finitely blocked. Under AW's definitions that is false: dark always implies finitely blocked, with B equal to the convex-corner lifts. Corner deaths matter only through B. Convex corners are regular on X, so a convex-corner death isn't a death on X; it is a membership in B. AW allow an arbitrary finite B, so the theorem absorbs corner deaths.

d216's review reached the same convention via Wolecki's "trajectories stop upon hitting a vertex" (`d216-review-periodic-obstruction/review.md`, Claim 1).

**Gap (low).** Step 5 (line 25) says "every straight connection on X between those lifts would meet a physical corner lift". It should say "every segment from p̃ to q̃ not through a zero meets a regular convex-corner lift". That matches AW's segment convention word for word. The logic is unaffected.

### 3. The projection step is complete but conditional, and the note doesn't say so (check 3)

**Verdict: the logic is correct, and the status label is missing. This is the main gap.**

The argument at line 31 runs as follows:

1. The finite-flat theorem makes the marked dark set, on each wall-and-mark cell C, a finite union of pieces L ∩ C.
2. Forgetting marks is a linear surjection, and L ∩ C is relatively open and convex. So each image is relatively open in its affine span.
3. A full-dimensional span would give an open set of rooms that each carry a dark distinct interior pair. That contradicts (A).
4. There are finitely many cells and pieces, so the exceptional rooms lie in finitely many proper subspaces.

I checked each step. The distinction at line 17 between marked properness and projection is real: a section of the forgetful map has full projection. The note correctly fills that gap with (A), not with properness. The normalized-chart remark (line 33) is also correct.

**Status of the input.** The note says "Use the marked finite-flat theorem" and "Using the project's finite-flat description … gives the stronger conclusion" (lines 11 and 31). It doesn't record that the theorem is conditional:

- `d70-writeup/RESULTS.md:1167-1171`: "Finite-flat theorem (`parametric-orbits.md`; d132: sound logic, one HIGH citation gap)."
- `RESULTS.md:1178-1180`: d134 "Closes d132 gap 1 … Still open: d132 gap 2 (semialgebraic parameter map)."
- `RESULTS.md:1462`: "MEDIUM (inherited): finite-flat (d132/d134) and the classifying-map completion (d186: sketch)."
- `d186-review-crossing/review.md:258-266`: the all-word result "is conditional", resting on d132, on d134 ("still has open gaps"), and on a classifying-map paragraph that "is also a sketch."
- The gap-2 completion the note cites, `qclass-closure/bbbb/l1-pointed-chart-map.md:31`, says of itself: "The explicit classifying map is the additional proof submitted here for review." I found no review of it.

So (B) holds only if d132 gap 2 is closed (l1-pointed-chart-map.md, unreviewed) and d134's medium gaps are closed. The note should label (B) as conditional on these, in the "Result and scope" paragraph at line 11.

**Without the finite-flat theorem.** (A) alone already gives a weaker version of (B). The exceptional rooms lie in a countable union of proper hyperplanes defined over ℝ ∩ ℚ̄, so they have empty interior and measure zero. The finite-flat theorem is needed only to go from "countable" to "finite".

### 4. Named controls are consistent (check 4)

**R22.** R22 is a lattice room. Its lengths are rational, so step 2 fails. Its unfolding is square-tiled, so it is a torus cover, and AW's Assumption 3.2 and Theorem 3.6 don't apply at all. Nothing in (A) implies R22 is lit.

R22's marks are periodic on its closed orbit but aren't Q̃-periodic. d216 warned that misapplying the full-locus Theorem 1.4 there "would wrongly discard R22" (`d216-review-periodic-obstruction/review.md`, Claim 2). The note applies Theorem 1.4 only at rooms whose orbit closure is Q̃, so it avoids that error.

The two-sided ε test the note cites (`qclass-closure/bbbb/compactness-real-pairs.md:38-46`) says the pair is dark only at ε = 0 on |ε| < 1/2. This fits R22 lying on a proper exceptional set. The note's own caveat (line 37) is correct: lighting one pair after a shift doesn't light every pair.

**D140.** The genus-9 example has absolute period lattice ℤ² (`d140-review-halfturn/review.md:43`). So it is a torus cover, and Assumption 3.2 fails before step 3 is reached. The note says "This is exactly where step 3 fails" (line 39). That is true but incomplete: Theorem 3.6 doesn't apply at all.

The note's other D140 claims match the review:

- The quotient has an interior π-cone point and is not a room (`d140-review-halfturn/review.md:54`).
- The example is a single surface, not an open family.

**D14.** The note's description (line 38) is limited to what d14 records. I didn't find a d14 statement that conflicts with (A).

### 5. (A) is already in the project; (B) is new as a written combination (check 5)

**Prior project work.** `d18-incommensurable/exploration.md:184-201`, Theorem B: "Let P satisfy G, or only: the orbit closure of X(P) is a component of L. Then: 1. distinct non-vertex points p, q (interior or on walls) are lit; 2. an interior point p is lit from itself; 3. a vertex and a non-vertex point are joined by a path with no other vertex contact."

Its proof uses the same chain as the note:

- the unfolding into L, and the room dictionary (`:179`);
- Wright's real number field (Proposition 1, `:152`);
- X_min = X and Q_min = DP (Proposition 2, `:170`);
- Theorem 1.4, then Theorem 3.6.

d18 also states the empty-interior consequence: "no dark pair is stable in an open set of lengths" (`:281`). It is logged as "done; unreviewed" (`coordinator-log.md:738`).

The same Möbius-symmetry and Theorem 1.4 step also appears in the reviewed d89 note, `qclass-closure/bbbb/dark-locus.md:38`. RESULTS also lists "Irrational rooms through Apisa-Wright = d35, d216, generic-line.md" (`RESULTS.md:1949`).

`d14-lemma-h/proof.md` and `marked-algebraicity.md` contain no generic-lighting statement.

So (A) isn't new to the project. The note's step 3 differs from d18 Proposition 2 in a minor way: the note uses a rational-rank argument, while d18 uses a genus bound on rational subspaces. Both are correct.

**Literature.** AW Theorem 1.1(2) (p. 2) covers all orthogonal non-rectangle-tiled polygons, but only gives "each point is finitely blocked from only finitely many other points". LMW and Wolecki give finiteness of dark targets or dark pairs, not "every pair lit". Apisa (arXiv 1710.05505) settles r = 1, as read in d18 (`:120-127`).

My guess, from one web search and reading these papers: no published source states (A) for r ≥ 2 explicitly. It is a short corollary of AW Theorems 1.4 and 3.6 plus Wright Theorem 1.1. It is not a new theorem.

**(B).** I found no earlier note that projects the finite-flat marked set to a finite union of proper affine subspaces of the room chart. Grepping `qclass-closure/bbbb/*.md` and RESULTS for "proper affine subspace", "proper hyperplane", "open set of dark", and "projected span" finds only this note. (B) is new as a written statement. It is conditional, as finding 3 says.

### 6. Smaller gaps

- **Naming (low).** "Lemma D" already names other results: d16's reviewed Lemma D (`RESULTS.md:220`) and d15/d169's Lemma D (`RESULTS.md:1387`). Rename the result to avoid collisions.
- **Citation (low).** The note cites AEZ "sections 3.1 and 3.3, equation (3.1)" for the period coordinates. That matches AEZ section 3.3, where equation (3.1) writes the billiard periods as 2|P_iP_(i+1)| times a fixed phase. It is correct.
- **Scope (low).** d18 Theorem B also covers wall points and self-pairs. The note could cite d18 and inherit those statements, instead of proving the interior case again.

## Effect on the payoff

The compactness route keeps this step only conditionally. Generic lighting (A) was already available from d18, so the new content is (B). (B) holds once d132 gap 2 (`l1-pointed-chart-map.md`) and d134 are closed by review.

Even then, as the note says (line 43), the step gives no list of the exceptional subspaces. The flats need not be rational (`RESULTS.md:1169-1170`), and lattice rooms are dense. So the remaining W ≤ 20 task is still to exclude dark lattice pairs on an unknown finite family of subspaces. The step doesn't decide which subspaces those are.
