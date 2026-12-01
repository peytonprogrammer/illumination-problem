SOUND WITH GAPS

# D271: review of mark-boundary.md (ten-wall mark-contact lemma)

Date: 2026-11-30. Reviewer: independent referee.

- Snapshot: `snapshot-mark-boundary.md`, SHA-1 `ceb3c209e13cae7fd117b429869413b565f23f5c`. It is byte-identical to the live `qclass-closure/bbbb/mark-boundary.md`. I edited neither file. "note:N" means line N of the snapshot.
- Context read: d80 note (`high-valency-geometry.md`) and its review, d89 review, d266, d267, d268 and d270 reviews (verdicts and dependency findings), `dark-locus.md` (rank section), the 8052 `mechanism-audit.md` (D271 scope count), and the coordinator log entry for d271.
- Primary source: Apisa and Wright, "Marked points on translation surfaces", arXiv 1708.03411v3, read with `pdftotext`. Excerpts are in `citations.log`. EMM, AEM and LMW statements are taken from d268 (which fetched them) and from memory where marked.
- Script: `checks.py`, log `checks.log`. It checks stratum dimensions for r = 1 to 3, automorphisms of K4 and the prism, Riemann-Hurwitz bookkeeping at n = 4 and 6, and the reflex branches. It touches no room, ray, direction or word. CPU under 1 s.

## Summary

I found no mathematical error. The parity argument, which you flagged as the most likely failure, is correct. The coupled-motion exclusions are correct, given d80's area-independent sections and d16. The gaps are missing citations, compressed standard steps, and one scope problem in how the payoff is stated.

The scope problem matters for planning. The lemma covers only **intact** M labels. On 8052 that is 173 of the 9,695 M labels (1.7% of 9,891 labels), not about 98%. The other 9,522 M labels also degenerate the room and fall outside the lemma. Source: the D271 scope count table in `d238-w10-theorem/8052-compact/mechanism-audit.md`.

## Gaps

| # | Severity | Step | Gap |
|---|---|---|---|
| 1 | Medium | Payoff (note:5) and handoff (note:90). Scope, not soundness. | The lemma needs the limit room in the original stratum. On 8052 only 173 M labels are intact. 9,522 M labels combine mark contact with room degeneration, and the lemma gives no collar there. The "about 98%" figure counts all M labels. The note says the split wasn't counted. The audit has since counted it. |
| 2 | Low | "From a dark flat" (note:38) | The finite-flat sentence isn't load-bearing. The proof actually uses d89's minimal four-label locus N in the closed dark set D₄, the marked EMM finite-union theorem, and marked algebraicity (d268). The note should name these inputs and say the result is conditional on marked EMM, which has no published proof (d268). It should also say why the limit room lies in M: M is closed in the unmarked stratum, and the hypothesis keeps the limit in that stratum. |
| 3 | Low | Step 1 (note:29) | Correct, but cite Avila-Eskin-Möller for symplecticity of the absolute projection. Also say explicitly that parity holds only inside the room-double locus. All 2r + 4 singularities have odd order, so the anti-invariant cohomology has no rel. In the abelian unfolding stratum H(2^r) parity fails: H(2,2) has dimension 7 (`checks.log`). The note works in the right space, but a reader could misapply the step to the unfolding. |
| 4 | Low | Step 2 (note:30) | Correct. Two compressed points: if M is only immersed, work on its normalization; and the dimension bound is Krull's principal ideal theorem on each local branch of Z, valid because Z is irreducible and not inside the corner section. |
| 5 | Low | Non-torus coupled motion (note:47) | Citation precision. "Finitely many periodic points" is AW Theorem 1.2 (Eskin-Filip-Wright), valid at every rank. The factorization through Q is AW Lemma 3.3. Theorem 3.6 needs only Assumption 3.2 (not a torus cover); it has no rank hypothesis. The note should state the translation from physical darkness to AW's blocking: B is the set of convex-corner lifts, which are regular points of X, and AW's segments already avoid zeros (proof of Lemma 3.7). |
| 6 | Low | Torus step 1 (note:57-63) | The new branch-count argument replaces d80's alternating-group step and is correct. It relies on d80 inequality (1) and d80's generic DP-darkness of the moving component. The d80 review accepted both, and neither uses n ≥ 120. Add that Z is nonempty because r ≥ 1, and that d16 carries its reviewed corrections and the Wolecki caveat recorded in d80 review finding 1. |
| 7 | Low | Torus step 2 (note:69) | The claim "only v = ζu" should cite d80's reflex computation. With \|a\| = \|b\| = 1, λ³ = −a/b, one root has λ² = 1 and is excluded. The other two give v = ζu and v = ζ²u on Q, each transverse to the diagonal (`checks.log`, part 4). Since the graph includes transposes, a contributing reflex contributes exactly 2, so d equals the number of contributing reflexes. |
| 8 | Low | Hypothesis (note:11, note:15, note:90) | The lemma statement is precise: a neighborhood of one fixed strictly simple room, same turn type, all corners distinct. For face labels, the audit's "intact" test (every original wall gap stays positive) is a checkable sufficient condition. The note should state that test. It should also say that ε comes from a finite subcover only on compact sets of intact rooms. Near a degenerate subface ε can shrink to zero, so the compactness induction must send those sequences to the degeneration labels. |

## Check 1: the parity claim (step c)

**Verdict: correct.**

- **Which stratum.** The room double Q lies in the quadratic stratum Q(1^r, −1^(r+4)) with labeled corners. Its dimension is 2r + 2 = 2g, where g = r + 1 is the genus of the orientation double X (`checks.log`, part 1; also d89 and d266).
- **No rel.** Every singularity has odd order, so each has one preimage on X and the deck involution fixes it. Relative classes from these points are invariant. So the anti-invariant part of H¹(X, Σ) equals H¹(X)⁻, which is absolute. Labeling the convex corners adds marked J-fixed regular points on X, and their relative classes are also invariant. The tangent of any invariant locus inside this stratum therefore injects into absolute cohomology.
- **Even dimension.** By Avila-Eskin-Möller the absolute projection of the tangent is symplectic, so every invariant locus here has complex dimension 2·rank. This holds for proper subloci too. A closed invariant set is a finite union of such loci (EMM), so every component has even dimension. This step can even avoid marked EMM: map the set to H(2^r) and use unmarked EMM there.
- **Abelian versus quadratic.** The claim is false in the unfolding stratum H(2^r) for even r, where the dimension 3r + 1 is odd. The argument never leaves the room-double locus: the collision locus is a subset of M, and M lies inside that locus. So the argument is valid.
- **Collision gives odd dimension.** Z is the closure of a periodic marking inside the trivialized bundle P¹ × M. It is irreducible of dimension d = dim M and GL⁺(2,R)-invariant. The action extends continuously to collided points, because the affine map is a homeomorphism of the sphere. A corner section is a graph over M, so it is locally cut out by one equation. Z is not inside it, because generic marked points are not corners. So every component of the intersection has dimension exactly d − 1. It projects isomorphically into M as a closed invariant set of odd dimension d − 1. That contradicts the previous bullet. The mirror-label collision (step 4) works the same way. Y is finite over M by steps 2 and 3, so the image of Y ∩ diagonal keeps dimension d − 1. I checked step 3's properness and finiteness. A positive-dimensional fiber would be the whole sphere and would contain corners.
- **Rank one.** Here d = 2, and a collision locus would have dimension 1. That's below the dimension of a single GL⁺ orbit. The note's remark (note:34) is correct.

## Check 2: Apisa-Wright and rank (step b)

**Verdict: no rank problem.** The note doesn't use AW's classification of marked points (Theorems 1.3 and 1.4). Its dichotomy is the kernel dimension of the linear projection N → M:

- Zero kernel means each label is M-periodic in AW's sense ("a 1-point marking over M of the same dimension as M"). That definition has no rank condition.
- Positive kernel gives a real arc in one room (d89, reviewed sound). LMW per-source finiteness makes both endpoints move. The note's transfer to Q (note:21) by a cover branched over the corners is compressed but standard.

Theorem 1.4 excludes the rank-one strata Q(−1⁴), Q(2, −1²) and Q(2²). The note doesn't use it, so that exclusion doesn't matter. The non-torus section uses Theorems 1.2 and 3.6 and Lemma 3.3. None has a rank hypothesis. Theorem 3.6 states: "If x1 and x2 are finitely blocked on (X, ω), then either they are both M-periodic points or zeros ... or π_Qmin(x1) = π_Qmin(x2)." Its only standing assumption is that X is not a torus cover.

The quotient count checks. The four labels s, s̄, t, t̄ are distinct points of Q, so deg f ≥ 4. Q_min is a sphere. If it had no zero, it would be the four-pole pillowcase, and X would cover a torus. Over a zero of order m, local degree e gives order e(m + 2) − 2 ≥ 1, and order 1 forces e = m = 1. So the fiber has deg f ≥ 4 simple zeros, but Q has r ≤ 3. Correct.

## Check 3: coupled motion on torus covers (step d)

**Verdict: correct, given d80's area-independent parts.**

- **Degree bound.** The relation D/n·(a² + b²) ≤ 3r is d80's (1). The d80 review (§2) checked it, and it doesn't use n ≥ 120. D/n is the degree of F onto each individual pullback, so it is a positive integer. If \|a\| ≠ \|b\|, then a² + b² ≥ 5, so D/n = 1. Both pullbacks are then isomorphic to F over the parameter torus. Their branch sets have b²\|Z\| and a²\|Z\| points. These differ, which is a contradiction. This step is new and correct.
- **Placement and sheets.** The equal-speed placement (c = 0, integral heights of equal parity) is d80 §3, also area-independent. The four labels lie in one regular real fiber of f. The four cross components are generically DP-dark.
- **Valency bound.** The graph correspondence has bidegree (d, d), so it meets the diagonal 2d times. Regular coincidences are lit by a short chord. Convex corners are unramified. At a reflex corner f = u³, so the off-diagonal branches are v = ζu and v = ζ²u, each with multiplicity 1. A contributing branch closes a triangle under the local 3-cycle. So d is the number of contributing reflexes, 2 ≤ d ≤ r ≤ 3.
- **d = 2.** Excluded. By vertex transitivity all components would be 4-cycles, but a contributing reflex forces a triangle.
- **Cubic classification.** I checked the proof by hand. With two triangles at a vertex, the outer vertex of the diamond lies in only one triangle, so that case is impossible. With one triangle per vertex, a 4-cycle uses two matching edges between the same two triangles. The stabilizer of a triangle is transitive on its vertices, so the block sizes are equal, which forces a prism.
- **Connectedness.** On blocks, the pole monodromy has order at most 2, because each 3-cycle stays inside one component. So N is a pillowcase. X → E factors through E′ → E. Primitive periods (2Z², from the doubled walls and gcd normalization) force degree 1.
- **Prism.** Every order-3 automorphism has cycle type (3,3) (`checks.log`, part 2). Squaring a pole monodromy leaves one 3-cycle per reflex over that pole, so each pole has 0 or 2 reflexes. That contradicts r = 3.
- **K4.** Riemann-Hurwitz gives no regular points over poles (`checks.log`, part 3). So all ramification is odd, and the real-point count is constant on the real circle of B. It equals 4 near the unramified pole, but it is 0 at the marked fiber, which has two nonreal conjugate pairs. Correct.

  Side remark: K4 is physically vacuous. Normalized area 4 means a tetromino, and tetrominoes have at most 8 walls. The argument doesn't need this.

## Check 4: the face and the stratum (step a)

**Verdict: correct under the stated hypothesis.** The proof never applies finite-flat at the face. All sequence terms lie in the four-label stratum, where marked EMM gives a minimal N. The limit is used only through closures over M:

- In the zero-kernel case, the limit lies in the closure Y over the limit room. That room lies in M because M is closed in the unmarked stratum and the hypothesis keeps the limit there.
- The positive-kernel case is excluded at each sample room, with no limit.

If the limit room leaves the stratum, M's closure is not available and the argument gives nothing. The note says this. See gap 2 for the dependency wording.

## Check 5: precision of the hypothesis

The theorem statement is precise enough to check. See gap 8 for the face-label test and the uniformity caveat.

## Check 6: prior work

- No earlier note in BB or D proves or refutes the periodic-collision lemma. I searched for parity, odd-dimension and collision arguments and found none. The only hit was this note.
- d89 supplies the four-label locus, the mirror step and the no-rel fact.
- d80 supplies the intersection bound and the equal-speed placement.
- The r ≤ 3 graph argument and the branch-count replacement of the A_m step are new.
- d35's observation stands. AW's argument fails on torus covers, and the note handles them separately.
- `dark-locus.md` uses AW Theorem 1.4 in a different context, a high-rank upper bound at r = 8. That use is consistent with this note.

## Re-run

    cd .context/illumination-generalization-2026-11-06/fable/directions-2026-11-09/d271-review-mark-boundary && python3 -B checks.py > checks.log
