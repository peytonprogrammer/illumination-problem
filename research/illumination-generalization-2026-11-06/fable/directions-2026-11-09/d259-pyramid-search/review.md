# Review: mask 761 computer-assisted proof (snapshot)

Target: `mask761-proof.snapshot.md` (copy of `../d238-w10-theorem/mask761-proof.md`).
Context read: `bbbb/t10-pyramid.md`, `bbbb/t10-pyramid-2.md`, `../d238-w10-theorem/onepass.py`, `README.md`, `verify_761.py`, `mask761.smt2`, `../d172-review-pyramid/review.md`, `../d169-review-d15r3/review.md` and `checks.log`.

**Verdict: SOUND WITH GAPS.** The mathematics is correct. The gate formulas give legal chords, all four necessary inequalities are proved with the right strictness, and the SMT relaxation is a faithful, valid enlargement. The gaps are presentation and dependency gaps. None changes the conclusion, and this review closes each one in the text below.

Checks: `review_checks.py`, output in `review_checks.log`. Result: 27 PASS, 0 FAIL, under 1 CPU-second. Six named rooms (five for the axis checks, one extra for argument 1), exact integers and `Fraction`, no parameter search.

## 1. Gate formulas and windows

- **Formulas.** The line from s = σx + 2kw to z + 2ui over travel D sits at (Ls + a(z+2ui))/D after travel a and at (bs + (a+d)(z+2ui))/D after travel a+d. Subtracting 2ui gives the snapshot's DF. The identity F = R + bE/L also holds. Both are confirmed at 2,000 random rational points.
- **Vertical legality.** If |E| < w, the crossing at y = h+d is at |E| in [0, w). Zero lies on the straight left wall, which runs from (0, −q) to (0, h+d+f), so it's a regular reflection point. On (−w, w) the 2w fold and the 2u fold agree in position and velocity sign. If |F| < u, the crossing at y = h avoids the reflex corner (u, h), and the 2u and 2V folds agree on (−u, u). The last segment runs monotonically from F to z in (−u, V). It crosses x = 0 at most once and ends at the actual target z in (u, V). Corners (w, h+d), (u, h), (u, h+d), and (V, h) lie only on the two gate levels, where the ray is strictly inside the opening. So a strict witness is a legal chord with the correct terminal image.
- **Horizontal legality.** With the substitution, the first opening is [0, h] with the reflex end h. The second is [0, U] with both ends reflex, and 0 < F < U avoids both. Because F > 0, the crossing is in an unreflected copy of the middle band, so no reflection of the target is needed. The last segment runs from F to U+a inside (0, U+a), which lies in (−q, U+f) since a < f. The window 0 < F < U is only sufficient (it drops reflected crossings with F < 0). The proof uses only sufficiency, so that loss is harmless.
- **onepass.py spot checks.** In five named rooms, every formula hit with |i|, |k| ≤ 8 replays as a hit in `onepass.sweep`. In the four small rooms it is also in the full one-pass list, and the first 12 hits per room trace to the target with the d170/d172 polygon tracer, with no corner contact. The rooms are R1 (4,5,9;1,4,1,2;1,8,1,3) with all four inequalities, R2 the t10-pyramid-2 candidate (24,30,1800;2,16,5,6;1,90,4,15), R3 (3,9,20;1,5,1,5;1,17,4,4) with inequalities 3 and 4 at equality, R4 (2,6,9;1,5,1,3;1,8,2,4) failing only inequality 4, and R5 (4,5,9;1,4,1,6;1,8,5,3) failing only inequality 2.

## 2. The four necessary inequalities

Each is proved by constructing a hit, so only sufficiency of the windows is needed.

1. **wb > ud.** With |R| ≤ ub/L and |E| ≤ wL/D, |F| < u reduces to bwL < udD. This follows from wb ≤ ud and L < D, strictly. Correct. Construction replayed in R6 = (2,4,6;1,3,1,2;1,5,1,2), where wb = ud = 4.
2. **a < L.** The center c = −RL/b has |c| ≤ u < uL/b, so 0 lies in both intervals and they overlap. The intersection length is min(2w, 2uL/b, w + uL/b − |c|) ≥ min(2w, 2uL/b, w + ud/b), and each term exceeds w (uL > wb because u > w and L > b). An open interval longer than w meets any progression with spacing at most w. Correct. Construction replayed in R5.
3. **D′ ≤ 2L′.** The local R′ spacing is 2Ub′/L′, which is at most U when d′ ≥ b′, so [0, U] holds some R′. Otherwise R′(i=0) = d′(U+a)/L′ ≤ U reduces to d′a ≤ Ub′, which follows from d′ < b′ and a < U. Here a < U uses inequality 2 and b < h, as the snapshot says. The pulled-back interval has length UL′/b′ > h with 0 in its closure, and clipping to (−h, h) leaves an open interval of length at least h. A progression with spacing 2hL′/D′ < h meets it. Correct, including the endpoint cases R′ = 0 and R′ = U. Construction replayed in R2, the room with 0 vertical hits.
4. **d′ ≤ 3b′.** If d′ > 3b′, then b′/L′ < 1/4 and b′/D′ < 1/4. So |F′ − U/2| < (U+h)/4 < U/2 and |E′| ≤ hL′/D′ < h. Correct. Construction replayed in R4.

## 3. SMT encoding

- `verify_761.model()` reproduces `mask761.smt2` byte for byte. The witness list matches the snapshot.
- All 39 polynomials (7 assumptions, 32 margins) are exactly bilinear, so the unit-vector coefficient extraction is exact. Each was checked at 50 random integer points.
- At 500 random ordered rooms, the assumptions equal I1, u·I2, b·I4, and Yⱼ·I3 with the right strictness. The margins equal wD ∓ DE and uD ∓ DF, and "all four margins positive" equals a strict hit.
- All Xᵢ and Yⱼ are positive in a strict placement, so pᵢⱼ > 0 holds. Each constraint is a linear function of the products. So every actual room that misses all eight witnesses gives a feasible product table, and the relaxation only enlarges the feasible set.
- Z3 5.4.1 on the file, my own Z3 rebuild from the polynomials, and cvc5 1.4.2 on the generated text all return unsat. The assumptions alone are satisfiable, so the certificate isn't vacuous. Dropping I1, I2, I4, I3·a, or I3·d makes it satisfiable. Dropping I3·b or I3·(h−b) alone leaves it unsat, so those two products are redundant.
- In R1 and R3, which satisfy all four inequalities, the passing witnesses are (0,0,−1), (1,0,−1) and (0,−3,1), (0,−2,1). Each replays in `onepass.sweep` and in the polygon tracer.

## 4. Scope

d169 `checks.log` lists exactly 1 uncovered pair for mask 761, ((1,7),(5,3)). The rows of `#../##./###/#..` from the bottom up are column 0, columns 0 to 2, columns 0 to 1, and column 0. This matches the onepass.py room. Position (1,7) is column 0 open by top row open, which is 0 < x < w and 0 < a < f. Position (5,3) is column 2 open by broad row open, which is u < z < V and 0 < b < h. So the snapshot's strict placement is exactly this pair type. The proof uses real arithmetic only, so it covers every real realization, including wb ≤ ud. With d169's certificates, every pair of real interior points in every mask-761 room is lit. That includes all lattice placements.

## Gaps

1. **Low. Chord legality is cited, not proved (Gate coordinates paragraph).** "These are the t10-pyramid-2 folding rules" points to an unreviewed note. The proof should state the fold-agreement and corner-avoidance argument in section 1 above. It should also say that 0 < F < U is only sufficient, which is all the proof uses.
2. **Low. Scope attribution (Claim paragraph).** The open list comes from d169 (Theorem 3, reviewed sound with gaps), not from d172. The claim should name the frame map from (1,7)-(5,3) to the onepass.py placement, as in section 4. It should also say the result holds for real dimensions and covers wb ≤ ud too.
3. **Low. Reproduction paths (Reproduction paragraph).** The snapshot sits in d259, but `verify_761.py` and `mask761.smt2` are in `../d238-w10-theorem/`. Running `verify_761.py` also overwrites `mask761.smt2` in the working directory.
4. **Low. Inequality 2 omits the overlap step.** The length bound min(2w, 2uL/b, w + ud/b) needs |c| ≤ u < uL/b, so that both intervals contain 0. The step is true but unstated.
5. **Observation, not a gap.** Two of the four I3 products (with b and with h−b) are redundant for unsat.

## Commands run

```
/tmp/illum-smt/bin/python -B review_checks.py > review_checks.log 2>&1
```

The script imports `onepass.py` and `verify_761.py` from `../d238-w10-theorem/` without modifying them. It runs Z3 on `mask761.smt2` through `z3.Solver.from_file` and cvc5 1.4.2 through its Python parser.
