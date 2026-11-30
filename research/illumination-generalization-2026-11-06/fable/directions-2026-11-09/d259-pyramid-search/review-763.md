# Review: mask 763 rounding proof

Target: `mask763-rounding.md`, SHA-256 prefix dfa31889f2c87442 (confirmed). SMT input `mask763-narrow.smt2`, prefix 8ffa6aec94e8e9b8.
Context read: `mask763-windings.md`, `verify_763.py`, `mask763-narrow.smt2`, `../d238-w10-theorem/mask761-proof.md`, `../d238-w10-theorem/verify_761.py`, `review.md`, `onepass_masks.py`, `../d238-w10-theorem/onepass.py`, `../d169-review-d15r3/checks.log`, and the opening sections of `mask6131-rounding.md` and `mask5111-rounding.md` (for the reuse question only). I treated `gate-geometry-review.md` as a claim and didn't rely on it.

**Verdict: SOUND WITH GAPS.** The gate windows give legal chords, every rounding inequality holds with the stated strictness, the five regions cover the whole d169 residual for 763 including every boundary equality, and the SMT relaxation is a faithful enlargement that isn't vacuous. The gaps are unstated steps and a reproduction detail. None changes the conclusion.

Checks: `review_763_checks.py`, output in `review_763_checks.log`. Result: 45 PASS, 0 FAIL, 0.8 CPU-seconds. Five named rooms, exact integers and `Fraction`, no room-parameter sweep.

## 1. Gate legality

- **Geometry.** In the note's frame the rows are (−q,0) width u, (0,h) width V, (h,U) width u, (U,U+f) width w. The horizontal sweep visits column 2 with walls 0 and h, column 1 with walls −q and U, and column 0 with walls −q and U+f. At x=u both (u,0) and (u,h) are reflex. At x=w only (w,U) is reflex; (w,−q) is a smooth point of the straight floor y=−q on 0<x<u. `onepass_masks.plans` builds exactly these segments and singular sets for mask 763 (section 0 of the log).
- **First gate.** The start image v=h−b+2hk is an unreflected translate, so the column-2 fold sends v to h−b with the same velocity. The column-2 fold (walls 0, h) and the column-1 fold (walls −q, U) are both the identity on (0,h). They disagree on (−h,0), where the floor opens, so 0<E<h is the correct window, not |E|<h. Strictness avoids both reflex corners.
- **Second gate.** The column-1 fold has period 2M, so subtracting 2Mi keeps position and velocity. On (−q−M,U) both the column-1 fold and the column-0 fold are reflection about −q (identity above −q). The mirror of the reflex U about −q is −q−M, so the strict window excludes the reflex and its image. For F<−q the final leg reflects once on the floor y=−q, which is a wall for every x in (0,u). The leg ends at Z<U+f, so it meets no other wall.
- **Vertical chords.** The descent visits rows w, u, V only, and stays above h−b>0. Mask 763 differs from 761 only in the bottom row, so the 761 vertical legality argument and both vertical lists carry over unchanged.
- **Machine checks.** The fold agreement and its failure just outside each window hold at 399 grid points in three level sets. In five rooms, every formula-window witness with |i|,|k|≤6 hits in `onepass_masks`. The first 8 to 16 per room also trace to the target in the d170/d172 polygon tracer with no corner contact. Rooms R3 and R4 include horizontal witnesses with F<−q, and the R1 rule witness has F=−97/13<−q=−3 (16 contacts, traced). So the floor-bounce branch is exercised.

## 2. Rounding rules and coverage

I proved each hand step as a z3 implication over positive reals (negated goal unsat).

- **wb>ud and a<H.** These are 761 inequalities 1 and 2, proved from the vertical list alone. They give b>d and a<U.
- **Bullet 1, C≥B/2 and D>2L.** R has spacing 2MB/L, so the nearest error is at most MB/L. At fixed i, E has spacing 2hL/D, so |E−h/2|≤hL/D<h/2, strictly. Then F+q=eR+B·eE/L, so |F+q|<(M+h/2)B/L≤(2/3)(M+h/2)<M because h<M. Verified.
- **Bullet 2, C<B/2 and D>4L.** The spacing 2hL/D is below h/2, so some E lies in (0,h/2). F>0 is clear. F<U is equivalent to E<U−aC/B, and U−aC/B>U/2>h/2. Verified (see gap 1).
- **Wide column, C>3B and D≤2L.** Both subcases verified, including x>L in subcase 2 and the strict final inequalities dA≤dL<bL and dA<bC.
- **761 certificate region, D≤2L and C≤3B.** The 761 certificate uses the same tuple X=(x,w−x,u−w,z−u), Y=(a,d,b,h−b). Its hypothesis 3 is (L−A)Yⱼ≥0, which is D≤2L. Its hypothesis 4 is (3B−C)b≥0, which is C≤3B. Its hypotheses 1 and 2 hold on any 763 joint miss. Its eight vertical witnesses are legal in 763 because the vertical rows agree.
- **Coverage.** In linear real arithmetic over A,B,C>0, the five regions (bullet 1, bullet 2, 761 certificate, wide column, narrow) leave nothing uncovered. Boundaries: C=B/2 goes to bullet 1, D=2L to the D≤2L cases, C=3B to the 761 certificate, and D=4L with C<B/2 to the narrow SMT. d169 lists exactly one open pair for 763, ((1,7),(5,3)). The row string `#../##./###/##.` read bottom up gives widths u,V,u,w, and the pair is S in the top row over column 0 and T in the broad row over column 2. This is the note's strict placement.

## 3. SMT encoding

- The generator reproduces the stored file byte for byte, and its witness lists equal the note text.
- I parsed the stored file independently. It has 16 positivity assertions, 17 hypotheses, and 14 witness disjunctions. Each disjunct is `(<= margin 0)`, the negation of a strict margin.
- At 300 random rational rooms with pᵢⱼ=XᵢYⱼ, the 17 hypotheses equal Xᵢ(H−a)>0, Yⱼ(B−2C)>0, Yⱼ(A−L)>0, Yⱼ(3L−A)≥0, and wb−ud>0 with matching strictness. The 56 margins equal my own derivations from the developed straight line: wDv∓DvE and uDv∓DvF for the ten vertical witnesses, and DE, hD−DE, UD−DF for the four horizontal ones. The horizontal i=0 margins don't involve q, and E>0 forces F>0.
- Every positive placement makes each pᵢⱼ positive, and every constraint is linear in the products. So dropping the product identities only enlarges the feasible set, and each joint miss in the narrow region gives a feasible point.
- I rebuilt the formula from my own division-free margins by coefficient extraction, after checking exact bilinearity. Z3 5.4.1 and cvc5 1.4.2 both return unsat on the rebuild.
- **Not vacuous.** The assumptions alone are sat in the relaxation. Two actual rooms also satisfy every assumption: the note's narrow control and R5.
- **Ablations (information only).** Dropping the horizontal witnesses, the vertical witnesses, wb>ud, the Xᵢ(H−a) family, or the Yⱼ(3L−A) family each makes the formula sat. So each ingredient is used.

## 4. Spot rooms

Tuples give (w,u,V;q,h,d,f;x,z,a,b). Each room satisfies wb>ud and a<H.

| Room | Region | Rule witness | Numerator | Result |
|---|---|---|---|---|
| R1 (6,7,20;3,5,1,2;4,17,1,4), C=B/2 exactly | bullet 1 | horizontal i=1, k=−7; E=43/13, F=−97/13 | 94 | hit, traced, floor bounce |
| R2 (5,6,30;2,4,1,3;1,26,2,3) | bullet 2 | horizontal i=0, k=−3; E=1, F=11/5 | 30 | hit, traced |
| R3 (4,8,15;1,4,1,2;3,13,1,3), D=2L exactly | wide 1 | vertical (0,−1,+); E=−7/5, F=11/5 | 18 | hit, traced |
| R4 (20,24,30;1,3,1,2;19,28,1,2) | wide 2 | vertical (0,0,−); E=−29/4, F=9/2 | −47 | hit, traced |
| R5 (4,5,20;8,4,1,2;1,17,1,3), D=4L exactly | narrow | 3 vertical and 2 horizontal of the 14 pass | −36, −26, 34, 21, 13 | all hit, traced |

R1 sits on the C=B/2 boundary, R3 on D=2L, and R5 on D=4L. I also confirmed the note's three control numerators by hand: 32 is (1,−1,+), 13 is horizontal i=0, k=−1, 27 is wide subcase 1 with k=−1, and −55 is wide subcase 2.

## Gaps

1. **Low. Bullet 2 skips a step** (mask763-rounding.md, "Scope and reduction", second bullet). The note says F<U "since E<U−aC/B", but the rule only gives E<h/2. The proof needs U−aC/B>U/2>h/2, from C<B/2 and a<U. The windings note mentions a<U but neither note states the chain.
2. **Low. Gate legality is delegated and terse** (mask763-rounding.md, paragraph beginning "For completeness"; mask763-windings.md, "Gate split"). The windings note asserts that the folds agree but doesn't name the fold functions. Two points deserve a sentence. First, the first window must be (0,h), because the folds disagree on (−h,0). Second, at x=w the window's lower end −q−M is the mirror of the reflex U, and (w,−q) is a smooth floor point. Section 1 above supplies both.
3. **Low. Vertical-list identity is asserted, not argued** (mask763-rounding.md, "Scope and reduction", and the 761-certificate paragraph). The note should say that the descent visits only rows w, u, V above h−b>0, so the changed bottom row (u instead of w) never enters. That justifies reusing 761 inequalities 1 and 2 and the 761 vertical witnesses.
4. **Low. Reproduction environment** (mask763-rounding.md, "Reproduction"). In `/tmp/illum-smt`, `z3` is at `/tmp/illum-smt/bin/z3` and isn't on PATH. No `cvc5` command-line binary exists; only the cvc5 1.4.2 Python module does. So `cvc5 --check-proofs mask763-narrow.smt2` doesn't run as written, and the proof-check claim isn't reproducible from the stated commands. The note should name the environment or give the Python call used.
5. **Low. Scope dependency** (first line and last paragraph of "Narrow middle column"). "Every pair ... in every positive real realization" relies on d169 Theorem 3, reviewed SOUND WITH GAPS, for the other 763 position types. This matches the 761 proof's dependency. The note should cite it.

**Observation for the 6131 and 5111 reviews (not a gap in 763).** The wide-column argument uses only w, u, x, z, a, d, b, with A=z−u, L=u−x, and D=z−x. Its hypotheses are wb>ud, a<d+b, and A≤L (that is, D≤2L). Subcase 1 needs C²≥wB and doesn't use C>3B. Subcase 2 needs C²<wB and only C>2B. In 5111 the note redefines A=z−e, so the reused argument must read z−u=t+A in place of A. The 761 certificate has the same requirement on X₃.

## Commands run

```sh
shasum -a 256 mask763-rounding.md mask763-narrow.smt2
/tmp/illum-smt/bin/python -B review_763_checks.py > review_763_checks.log 2>&1
```

The script imports `onepass_masks.py`, `verify_763.py`, and through them `../d238-w10-theorem/onepass.py` and `verify_761.py`, without modifying them. It checks the stored SMT file only by parsing and evaluating its forms. It runs the solvers on my independent rebuild: Z3 through the Python API and cvc5 1.4.2 through its Python parser.
