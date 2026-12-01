SOUND WITH GAPS

# D268: review of the revised marked-algebraicity.md (d134 gap 1)

Date: 2026-11-30. Reviewer: independent referee, reading and hand checks only. No scripts and no computations over rooms, directions, or parameters.

Reviewed file: `snapshot-marked-algebraicity.md` in this directory, SHA-1 `e03cd5d6433202d05e3736249607f11f0b69f9de`. It is byte-identical to the live copy `qclass-closure/bbbb/marked-algebraicity.md` at review time (same SHA-1). Neither file was edited. "note:N" means line N of the snapshot.

Context read: `d134-review-markalg/review.md`, the d134 snapshot `d95-review-queue/snapshots/marked-algebraicity.2026-11-21-2230.md` (cited as "old:N"), `d267-review-pointed-chart/review.md`, `d132-review-paramorb/review.md`, `d266-review-lemma-d/review.md:100-135`, `d89-review-dark-locus/review.md`, `qclass-closure/bbbb/dark-locus.md`, and `d70-writeup/RESULTS.md:889-893,1167-1185,2025-2028`.

Primary sources, fetched from arXiv into a scratch directory and read with `pdftotext`. No project information left the machine.

| Source | Version read |
| --- | --- |
| Eskin, Mirzakhani, Mohammadi (EMM) | arXiv 1305.3015v4 |
| Eskin, Mirzakhani, "Invariant and stationary measures" (EM) | arXiv 1302.3320v6 |
| Filip, "Splitting mixed Hodge structures over affine invariant manifolds" | arXiv 1311.2350v3 |
| Lelièvre, Monteil, Weiss (LMW) | arXiv 1407.2975v1 (only version; journal ref Geom. Topol. 20 (2016) 1737-1762) |
| Apisa, Wright, "Marked points on translation surfaces" | arXiv 1708.03411v3 |
| Apisa, Wright, "Reconstructing orbit closures from their boundaries" | arXiv 2011.08807v2 |
| Eskin, Filip, Wright (EFW) | arXiv 1702.02074v2 |
| Apisa, "GL2R-invariant measures in marked strata" | arXiv 1601.07894v2 |
| Mirzakhani, Wright, "The boundary of an affine invariant submanifold" (MW) | arXiv 1508.01446v4 |
| Chen, Wright, "The WYSIWYG compactification" (CW) | arXiv 1908.07436v3 |
| Wright, "Translation surfaces and their orbit closures" (survey) | arXiv 1411.1827 |
| Stacks Project tag 0E9C | web page, current |

SGA 1 Exposé XII is cited from memory. I didn't fetch it.

## Summary

The revision closes d134 gap 1. The descent paragraph (note:9) defines T algebraically as the cube-root torsor in the relative Picard scheme over a level chart. It builds the cover family étale-locally, shows the classifying maps agree on overlaps, and descends them to coarse spaces. I checked each step by hand and found no error. What remains is low: three standard inputs are named but not cited, and one identification is asserted. The revision also closes d134 gaps 2, 5, 6 and 7, and mostly closes gaps 3 and 4.

The marked EMM step is still an external input with no published proof. It has a second published source the project hasn't cited: Eskin and Mirzakhani, the authors of the measure classification, assert it in their introduction. No paper among Apisa-Wright, Chen-Wright, Eskin-Filip-Wright, Apisa, or Mirzakhani-Wright proves it. They all assume it.

## Findings

### 1. d134 gap 1 is closed (check 1)

**What gap 1 asked.** `d134-review-markalg/review.md:75`:

> **Medium: algebraicity of T, p and q is a sketch.** "Z algebraic" and "p(Z) algebraic" need p and q to be morphisms of quasi-projective coarse spaces. The universal cyclic cover exists only étale-locally on T, because the cube root is chosen locally. The induced map to the moduli stack of B must then descend to coarse spaces. To fix it, take T as the finite étale cover of A given by Riemann existence. Build the cover family on a finite étale refinement, and descend the classifying morphism to coarse spaces. The result is standard, but the note should state it in 3–4 sentences.

**What the revision supplies.** note:9, new relative to old:9:

> For descent, first work on a finite level chart of the marked moduli stack admitting a universal curve. The root classes form the pullback of multiplication by three on the relative Picard torsor. Étale-locally choose a representative line bundle and a cubing isomorphism, build the normalized cover, and take the resulting classifying map to upstairs coarse moduli. On the double overlap these maps agree: representatives differ locally by a base line bundle and a choice of scalar trivialization, and changing a cube-root trivialization gives an isomorphic cover after étale refinement. Morphisms to the coarse space descend as an étale sheaf. The construction is invariant under level changes and isomorphisms of the marked base; equivalently the forgetful stack morphisms induce the two morphisms of coarse spaces by the coarse universal property. Finiteness downstairs can be checked on the level chart then passed to its finite quotient; upstairs the finite inertia description below gives the same coarse correspondence.

**Hand check, step by step.**

- **T is algebraic.** Let S be the level chart with universal curve C → S and weighted branch divisor D_w = Σ w_i P_i, with w_i in {1, 2} and deg D_w = 3k. The root set R is the fiber of [3]: Pic^k_{C/S} → Pic^{3k}_{C/S} over the section [O(D_w)]. Multiplication by 3 on an abelian-scheme torsor is finite étale of degree 3^(2g) in characteristic 0. So R → S is finite étale, which matches the topological count of 3^(2g) covers per assignment (d134:21). This is the algebraic form of the Riemann-existence cover that gap 1 asked for. It is better, because it is algebraic by construction.
- **Representatives.** A point of R is represented by a line bundle L only étale-locally. The marks are sections of C → S, so after rigidifying along one, Zariski-locally suffices. The isomorphism L^3 ≅ O(D_w) is fixed up to a base line bundle and a unit. Both statements in note:9 are correct.
- **The cover family.** The normalized cyclic cover is given by Pardini-type data O ⊕ L^(-1) ⊕ L^(-2)(D_2), where D_2 is the weight-2 part. The branch divisor is a disjoint union of sections, so the cover is smooth over the base, and its formation commutes with base change. The local model is z ↦ z³ (note:11). note:9 compresses this to "form the cyclic cover and normalize". That's adequate but terse.
- **Agreement on overlaps.** Two representatives differ by π*N ⊗ L and a scalar c. After étale refinement N is trivial and c has a cube root. Rescaling L by c^(1/3) gives an isomorphism of covers. So the two classifying maps to the upstairs stack are 2-isomorphic and agree in the coarse space. Correct.
- **Descent.** The upstairs coarse space is an algebraic space, hence an étale sheaf, so the local maps glue to R → B_coarse. The level group G acts on R and S. The map is constant on G-orbits on ℂ-points, and R is reduced, so it factors through T = R/G. Correct.
- **p finite.** R → S is finite, S → A = S/G is finite, and R → T is surjective, so T → A is finite. This is the "check on the level chart then pass to its finite quotient" step. Correct.
- **q finite.** Two routes are given and both work. (a) Quasi-finiteness: Aut(Y, ω) is finite and each σ gives one quotient. Properness: the sequence argument at note:11, which d134:38 checked. Then GAGA for properness (SGA 1 XII) gives finiteness. (b) Inertia: the σ-locus with the required profile is open and closed in a closed part of the finite inertia of B. The inertia step is now stated in full (finding 2, gap 7).

**Residual items (all low):**

1. The existence of a "finite level chart of the marked moduli stack admitting a universal curve" isn't cited. It's standard: level-ℓ structure on M_{g,n} with ℓ ≥ 3, plus the Hodge-bundle stratum over it. d267:43 gives a shortcut. With at least one regular mark, (X, ω, marks) has trivial automorphisms, so A is already a fine moduli space and needs no chart.
2. The existence of coarse spaces for the upstairs stack and for T (Keel-Mori), and their quasi-projectivity, are used but not cited. Filip's Theorem 5.4 works in a finite cover of H(κ) with labelled zeros (Filip p. 5, "Orbifolds"), so B must be taken in a form where Filip applies. The note says "ordinary genuine-zero stratum", which is fine.
3. The last sentence of note:9 asserts that T equals the open and closed part of the σ-locus in the inertia of B. That's standard (curves with a ℤ/3 action and smooth quotient in families), but the note doesn't show it. It isn't load-bearing, because route (a) gives finiteness of q without it.
4. Compatibility of analytic structures is implicit. The analytification of R → S must be the covering space of topological triple covers, and the lifted GL⁺ action must be path lifting in it. This holds because R → S is finite étale, but the note doesn't say so. d267:75 flags the same unstated input for the period-coordinate structure on the analytified stratum.

**Verdict on gap 1: closed.** None of the four items is a mathematical gap. Each is a missing citation or a one-line remark.

### 2. The other d134 gaps (check 2)

| d134 gap | Status | Evidence | Relevant to finite-flat? |
| --- | --- | --- | --- |
| 2 (medium), application overstates | Closed | note:15 says d132's Schwarz-Christoffel map is "a separate assertion", that d116's main proof doesn't use Filip, and adds the Remark 1.6 step for quadratic strata. One wording nit: "D134 accepts" omits that d134 accepted subject to gap 1. | No. d267 supplies the chart map. |
| 3 (low), marked EMM is a one-sentence remark | Mostly closed | note:5 quotes LMW exactly and says "asserted there without a separate proof". It doesn't add the Apisa-Wright usage citations d134 asked for. It also misses the Eskin-Mirzakhani sentence (finding 4). | Yes, it is the remaining external dependency. |
| 4 (low), irreducibility citation | Mostly closed | note:13 adds SGA 1 XII §2. The precise statement is the connectedness comparison, Proposition 2.4 there (from memory). V_sm is irreducible, so it is Zariski-connected, so V_sm^an is connected. The argument then goes through. The citation of Filip p. 4 ("the Zariski and usual closure of a quasi-projective set coincide", 1311.2350v3, p. 4, Remark 1.6 paragraph) for "q(Y) algebraic" at note:13 is still missing. | Expository only. |
| 5 (low), reduction to orbit closures implicit | Closed | note:5: "Each EMM piece supports a full-support ergodic affine measure, so almost every point has dense orbit in that piece." This matches EMM Definitions 1.1-1.2 (ν₁ is ergodic and M₁ is its support). | Expository only. |
| 6 (low), zero-order bookkeeping | Closed | note:9: "Unbranched zeros lift to three zeros of the original order, and every fixed point has order congruent to two modulo three." Hand check: if σ(z) = ζz and ω = z^k dz, then σ*ω = ζ^(k+1) ω, so ζ^(k+1) = 1 and k ≡ 2 (mod 3). note:13 keeps the sentence about several quotient structures. | Expository only. |
| 7 (low), indirect Stacks citation | Closed | note:11: "Its diagonal is proper and unramified, hence quasi-finite and proper, hence finite. Base change along the diagonal gives finite inertia." This is correct. Stacks 0E9C reads: "Let g ≥ 2. The algebraic stack M̄_g is a Deligne-Mumford stack, proper and smooth over Spec(Z)." The upstairs genus is at least 3 (d134:29), so g ≥ 2 holds. | Expository only. |

The revision introduces no new error that I found. I compared old:5-15 with note:5-15 sentence by sentence. Every change is an addition except the rewritten note:15.

### 3. Citations (check 3)

| Citation in note | Status | What the source says | Match |
| --- | --- | --- | --- |
| EMM Thm 2.1 (1305.3015v4 p. 3) | Checked | "Suppose x ∈ H₁(α). Then, the orbit closure P x = SL(2,R)x is an affine invariant submanifold of H₁(α)." | Yes, for zero strata. EMM define H(α) with α "a partition of 2g − 2" and "zeroes [of] multiplicities α₁ … αₙ" (p. 1). EMM never mention marked points. |
| EMM Thm 2.2 (p. 3) | Checked | "Any closed P-invariant subset of H₁(α) is a finite union of affine invariant submanifolds." The proof (p. 16-17) uses Thm 2.1 and Thm 2.3. | Yes, for zero strata. The note uses it marked downstairs (via LMW) and unmarked upstairs (note:13), which is correct. |
| EMM Def 1.1-1.2 (p. 1-2) | Checked | Support M₁ of an ergodic ν₁; "a proper continuous map f : N → H₁(α)"; locally "a complex linear subspace defined over R in the period coordinates". | Supports note:5 and the "finitely many local branches" claim at note:13. |
| LMW §2.2, Thm 4 (1407.2975v1 p. 5) | Checked | Theorem 4 states orbit closures, countability and accumulation, not the finite-union theorem. The next sentence is "Note that the results of [EMM] work for strata with marked points, i.e. they allow αᵢ = 0." LMW label singularities (p. 3: "our convention is that singularities are labeled"). | The quote at note:5 is exact. "The results of [EMM]" covers EMM 2.2 as well as 2.1. Ordered labels match the note's "ordered distinct regular marks". |
| Filip Thm 5.4 (1311.2350v3 p. 22) | Checked | "The affine invariant manifold M is a quasi-projective algebraic subvariety of H, defined over Q̄." H = H(κ), and the zeros are called "the marked points (i.e. zeroes of the 1-form)" (p. 11). | Used only upstairs on a genuine-zero stratum. Correct. |
| Filip Rem 1.7 (p. 4-5) | Checked | Self-intersections handled by induction. "All the arguments are made in some finite cover of a stratum … the zeros of the 1-form are labeled. The results are invariant under passing to finite covers." | Matches the note's use. |
| Filip Rem 1.6 (p. 4) | Checked | "The algebraicity result also applies to strata of quadratic differentials. Indeed, these embed via the double-covering construction to strata of holomorphic 1-forms." | Matches note:15. With labels on the lifts of poles, the involution is unique (it fixes a labelled regular point and negates ω), so the double-cover map is injective and pullback works. Not used by finite-flat. |
| Stacks 0E9C | Checked | Quoted in finding 2. | Correct. |
| SGA 1 XII §2 | From memory | Connectedness comparison for schemes locally of finite type over ℂ. | Correct use. Cite the proposition number. |

### 4. The marked EMM step (check 4)

**It is a published assertion without proof, not a published theorem.** I searched every candidate source the brief named and four more. None proves orbit-closure classification, or the finite-union theorem, for strata with regular marked points.

| Source | What it says about marked points | Proof? |
| --- | --- | --- |
| LMW 1407.2975v1, p. 5 | "Note that the results of [EMM] work for strata with marked points, i.e. they allow αᵢ = 0." | No. |
| **Eskin-Mirzakhani 1302.3320v6, §1.1, p. 6** (not cited by the note or by d134) | "Other applications to rational billiards. All the above theorems apply also to the moduli spaces of flat surfaces with marked points." "The above theorems" are Prop. 1.3 (countability), Thm 1.4 (P-invariant measures are affine), Thm 1.5 (EMM orbit closures), Thm 1.6 and Thm 1.7. The technical part also mentions the case "\|Σ\| = 1 (and thus, in particular, there are no marked points)" (p. 170), which suggests Σ was meant to include marked points. | No. It covers orbit closures (EMM 2.1) but doesn't name EMM 2.2. LMW's sentence covers 2.2. |
| Mirzakhani-Wright 1508.01446v4, p. 7-8 | Convention: "Marked points where ω does not vanish will be considered to be zeros of ω of order zero", and partitions have "non-negative integers". Theorem 2.7, attributed to [EM, EMM15]: "Any closed GL(2,R) invariant subset of a stratum of connected translation surfaces is a finite union of affine invariant submanifolds." | No. It restates the theorem under a convention that includes marks. |
| Apisa-Wright 1708.03411v3, §1 and §4.2 | Defines an n-point marking as "an affine invariant submanifold N of H*ₙ". §4.2: "All theorems in [EFW18] apply to affine invariant submanifolds in H*ₙ". | No. It presupposes marked EMM and asserts the EFW extension. |
| Apisa-Wright 2011.08807v2, §1 and §1.3 | Cites "[EM18, EMM15]" and "[Fil16]" for orbit closures, then "we allow strata to parameterize surfaces with marked points; we treat marked points as zeros of order zero." | No. Convention plus citation. |
| Chen-Wright 1908.07436v3, §1 | Defines H(κ) with "zeros of order zero" and uses "Filip's result that orbit closures are algebraic varieties [Fil16b]" for orbit closures in it. | No. It also assumes marked algebraicity, which is what this note proves. |
| Apisa 1601.07894v2, §3 | Applies "Eskin-Mirzakhani-Mohammadi [EMM15]" to a closed invariant set in a marked stratum (proof of Thm 1.1). | No. |
| EFW 1702.02074v2 | Mentions only forthcoming work [AW] on "marked points and the illumination and security problems". | No. |
| Wright survey 1411.1827 | Uses Σ as marked points for zeros only. | No. |

**Conclusion.** No published theorem covers it. The strongest citation is two-part: Eskin-Mirzakhani §1.1 (orbit closures and measure classification, by the authors of the theorem) and LMW §2.2 (all EMM results, including finite union). The field uses it routinely (MW Thm 2.7, AW, CW, Apisa). The note should add the Eskin-Mirzakhani sentence.

**Can the cover remove it?** I tried and couldn't. The cover gives q(cl(GL·y)) = cl(GL·q(y)), an affine invariant submanifold N of B. But cl(GL·y) inside the finite branched cover q⁻¹(N) needn't be a union of sheets without an ergodicity argument for the lifted action, and that argument is essentially marked EMM again. d134:48 reaches the same conclusion. The finite-union step (EMM 2.2) is also needed directly, because the dark set E is a closed invariant set, not one orbit closure.

### 5. Minor points in the note (low)

1. note:13 says Y is pure of dimension d "by the local covering description up to finite orbifold groups". That's correct because p is finite étale on the level chart, but the sentence should say so.
2. note:13 applies "ordinary EMM 2.2" to q(Y) in B but doesn't mention the area-one slice and the cone. note:5 covers this for the marked case. Add "on the area-one slice, then cone" here too.
3. note:15 says "D134 accepts". Say "d134 accepts subject to its gap 1, which d268 closes".

## Recommended edits (all low)

1. Cite Eskin-Mirzakhani, arXiv 1302.3320, §1.1: "All the above theorems apply also to the moduli spaces of flat surfaces with marked points." Keep the LMW quote for EMM 2.2.
2. Cite a source for level charts, or use d267's trivial-inertia remark to drop them for A.
3. Cite Keel-Mori for coarse spaces, and Filip p. 4 for "Zariski closure equals usual closure".
4. Give SGA 1 XII Proposition 2.4 by number.
5. Add one sentence that R^an → S^an is the covering space of topological triple covers, so the lifted GL⁺ action is path lifting.

## Finite-flat theorem status after this review

Axial rooms, distinct interior marks, `parametric-orbits.md` §1-3:

1. **d132 gap 1 (Filip for marked strata): closed.** d134 closed it in substance. d134 gap 1, the only medium gap that was load-bearing, is now closed by the revision (finding 1). The residual items are low citations.
2. **d132 gap 2 (classifying map, semialgebraic pullback): closed** by `l1-pointed-chart-map.md` (d267), with low gaps. d267:43 also settles that its target stratum is d134's A.
3. **d132 gaps 3 to 6 (low):** addressed in the live `parametric-orbits.md`, unreviewed, not load-bearing (d267:104).
4. **External, load-bearing, unproved in print: marked EMM.** Precisely: EMM Theorem 2.2 (finite union) and Theorem 2.1 for H(2^r, 0^(r+6)) with ordered regular marks. Sources: LMW §2.2 (all EMM results) and Eskin-Mirzakhani §1.1 (orbit closures). It's used twice: by this note and by d132's local linearity.
5. **External, published, checked against the source:** EMM Defs 1.1-1.2, Filip Thm 5.4 and Rem 1.7, Stacks 0E9C, and Cluckers-Miller Thm 1.3 (d132).
6. **External, standard, from memory or uncited:** SGA 1 XII (connectedness and properness comparison), Keel-Mori coarse spaces, level-structure charts, the period-coordinate complex structure on the analytified stratum, o-minimality of ℝ_an,exp (d132), and the Schwarz-Christoffel theorem.
7. **Not covered:** the 45° extension. Its quartic-root classifying map is still a sketch (d267 finding 8).
8. **Unchanged:** existence only. There's no number of flats, no equations and no height bound, and the W ≤ 20 estimate doesn't move.

**Downstream.**

- **d266 claim (B)** is now unconditional modulo item 4. But (B) also rests on its claim (A), which uses the published Apisa-Wright theorems. Those theorems assume marked EMM and assert the EFW extension to H*ₙ (finding 4), so they add no new unpublished input.
- **Bounded denominators** (`dark-locus.md`, d89) uses marked EMM 2.2 and marked algebraicity (`dark-locus.md:22,28`). It also depends on d80 and on Apisa-Wright's high-rank theorem and Marked Points Theorem 1.4. d89 checked those from memory, not from the source (`d89-review-dark-locus/review.md:5,57`). So "unconditional apart from one published remark" holds for bounded denominators only if those published theorems are accepted as cited. I didn't check them here.
