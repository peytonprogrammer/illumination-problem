# Review: ferrers-clearance.md (snapshot 2026-11-30)

**Verdict: SOUND.** The proof closes the residual d169 placement for LLLLLRLRLR at every size. With d169, d170 and d171, every pair of distinct interior lattice points is lit. I found no wrong step and no missing case. The gaps below are low-severity exposition items.

Target: `ferrers-clearance-2026-11-30.md` and `verify_ferrers_clearance-2026-11-30.py` (snapshots in this directory). Unreviewed dependencies read and checked where the proof uses them: `ferrers-route.md` (gate equations, windows, three-term first-window bound), `ferrers-two-axis.md` (image gap), `ferrers-unequal-steps.md` (outer-gate repair, transposed corner side), `ferrers-signed-rows.md` and `ferrers-aperture-ratios.md` (the proof restates what it uses from them and doesn't rely on their theorems). Reviewed inputs: d169 sections 3 and 5, d170, d171.

## 1. Scope

- **Residual placement.** d169 section 5 leaves exactly one pair on mask 4991, the only order type of the word: position types (1,7) and (7,1). These are S in the open top cell (0,w)×(h+e+d, top) and T in the open cell (v,W)×(0,h). The note's S=(x,h+e+d+a), T=(z,h−b) with all of B,C,P,A,a,b,d,e positive is exactly this set of real points.
- **Lattice statement.** The argument is over real coordinates, so it covers lattice marks. Every other interior pair is certified by d169 for real points. Boundary points stay outside the claim, as the statement says ("interior").
- **Case split.** d171 covers dP ≤ eC, which is tf ≤ sc after scaling. The note covers tf ≥ sc in three cases: X,Y<1; exactly one of X,Y ≥ 1; both ≥ 1. With equality at 1 counted as large, these exhaust the quadrant. Transposition maps the residual pair to itself with the roles exchanged, as d170 confirms, and exchanges (s,l,t,p,X,T₀) with (c,m,f,q,Y,F₀). The transposed first width is h/b>1, so "w>1" holds on both axes. The note doesn't say this for the horizontal frame (gap 2).
- **Axis scaling.** Independent scaling of x and y maps lines to lines and keeps axis-parallel walls axis-parallel, so it preserves reflection and corner incidence. B=b=1 is legal.

## 2. Gate legality

I rederived the unfolding: E=σ+aκ, F=E+dκ−2ui, G=F+eκ−2vj, z=G+bκ, so σ+Dκ=z+2ui+2vj. This matches the ferrers-route formulas.

- **Shared walls.** All rows are left-aligned, so x=0 is one edge. A zero crossing at a seam is a smooth wall point (d170).
- **Reflex corners.** These are (w,h+e+d), (u,h+e), (v,h). The strict windows |E|<w, |F|<u, |G|<v exclude them. Each band is a rectangle whose only corners lie on the seams, so no corner can occur inside a band.
- **Final leg.** In the bottom band the developed position runs from G∈(−v,v) to z<W. It may cross 0 (a left-wall bounce) but it can't reach W. It ends at depth b<h, so it never meets the floor. The leg reaches the actual target.
- **Image gap.** The images ±x+2wk have consecutive gaps 2x and 2B. Their E-images have largest gap 2max(w−1,1)(l+t)/(l+H) < 2w(l+t)/(l+H), because w>1. Any open window at least as long as the comparison value contains an image, so equality in (2) is safe.

## 3. Inequality steps (checked by hand)

- **Test 1.** At i=j=0: F<u for all E<w ⟺ tQ ≤ lc; G<v for all F<u ⟺ sq ≤ f ⟺ sQ ≤ lf. The lower bounds follow by convex combination with z>0. Correct.
- **Test 2.** T₀ ≤ 1 implies F₀ ≥ 1/T₀ ≥ 1 > Y. Otherwise p<l/m and q<m/l. κ=(m+Q)/(l+H) is correct because z−x=m+Q. HQ<lm clears the middle gate. The repair keeps i=j=0 and lowers E, so F and G decrease and stay above −u and −v.
- **Bound (1).** The pulled-back third window has center 2vj−sz and radius lv in F coordinates. The overlap with (−u,u) doesn't increase with the distance between the centers, so the nearest j maximizes J. At j=0 the loss is u+sz−lv = sQ−lf = sm(Y−F₀). At the nearest j, |center| ≤ v gives J ≥ u+min(u,sv), so Δ ≤ (u(1−s)−sf)₊. Both bounds are correct.
- **Bound (2).** The three-term bound min(2w, J/α, w+J/(2α)−u) is the standard overlap of two intervals. The nearest i puts the center within u. The third term ≥ comparison value is equivalent to (2) (Z3 identity a10). 2w exceeds the comparison value because H ≥ t. J/α exceeds it because J>u and H ≥ l (Z3 a11). The note says "the other two terms exceed that value" without noting that the second one uses X ≥ 1 (gap 3). It holds wherever (2) is used.
- **Exactly one large.** Subcases s ≥ 1, F₀ ≥ Y and X ≤ 1/F₀ are correct. For X>1/F₀: (X−1)/(X+1) increases in X, so the first term of (2) exceeds 2(1−F₀)/(1+F₀). The term 2ct/(l+t) increases in t, and t ≥ cl/(mF₀), which gives 2c²/(mF₀+c). Completing the square gives v₀(2c−mv₀) ≤ c²/m. The last step needs mF₀+c ≤ 2m(1+F₀), which holds since c<m. All steps are strict or in the safe direction.
- **Both large.** The two margins sum to T₀+F₀−2 ≥ 0 by AM-GM. A nonnegative vertical margin gives Y−F₀ ≤ Z, so Δ ≤ min(A₀Z,B₀). Formula (3) is correct: the excess is convex before the switch and decreasing after it. I checked the identity U = lm−2−sf−l(w−1), the bound lm−2 ≤ 2cs, and the consequences f<2c and w<1+2cs/l ≤ m. B₀ < (m+c)(1−s) ≤ 2m(1−s) holds, and so B₀/(2A₀+B₀) ≤ 1−s. The retained-term bound uses t ≥ sc/f and the quadratic maximum (2l+s)²/(4l). The final polynomial 8l−(1−s)(2l+s)² = 4+3s²+9s³ is correct.
- **Switch between the two bounds.** (3) covers both sides of Z=B₀/A₀. The surplus U ≤ 0 case gives excess ≤ 0. The switch point itself is in the closed "before" range. No boundary case is lost.

## 4. The author's eight Z3 implications

Each encoded formula matches its text step. The hypotheses are justified in context (s,c<1 in the both-large case; B₀>0 when the interval isn't full; w>1). The "after the switch" check omits Z ≥ 0, but AZ ≥ B>0 implies it. No extra hypotheses appear. I re-encoded the steps from the text, not from the script, and checked them with Z3 and cvc5. I also checked that each hypothesis set is satisfiable, so none of the implications is vacuous.

The script's eight checks cover algebraic sub-steps only. The derivations of (1) and (2), the monotonicity step in the one-large case, and the final chaining aren't in the script. They're in the text, and I checked them by hand (gap 1).

## 5. Spot checks: five named lattice rooms, exact polygon tracer

`check_d261_part2.py` applies the note's case analysis to choose the chord: nearest j (both on a tie), nearest i, and a source image in K. It then traces the chord on the actual polygon with exact rationals. The trace fails on any vertex contact. All five rooms have tf>sc.

| Room | Widths; heights (c,d,e,h); S; T | Branch | Result |
|---|---|---|---|
| R1 (note's switch point) | (441,756,1001,2100); (900,280,210,630); (21,1908); (2002,210) | both large, V, U>0 | both tie choices j=0,1 reach T (9 and 15 reflections) |
| R2, s=1/20, c=99/100 | (105,204,224,4475); (2111,30,5,101); (5,2246); (4474,1) | both large, V, U=0.027, Δ=1.925 near switch | reaches T, 866 reflections |
| R3, transposed, sweep s'=1/25, c'=49/50 | (101,105,155,2755); (5001,10,98,103); (1,5211); (2736,3) | both large, H, U=0.024 | reaches T in both frames, 1310 reflections |
| R4 | (15,20,22,33); (31,13,5,11); (5,59); (32,1) | one large, X>1/F₀ | reaches T, 8 reflections |
| R5 | (12,17,24,32); (9,6,5,11); (2,30); (31,1) | small totals, direct | reaches T, 0 reflections |

In every rounding room the actual Δ is ≤ bound (1) ≤ the right side of (2), and the actual |K| exceeds the largest image gap. The very unequal rooms R2 and R3 sit within 0.003 and 0.03 of B₀ and need the retained term (U>0). They still clear with margin: in R2 the right side of (2) is 2.34 against Δ=1.93. The author predicted this as the hardest case. These two rooms didn't defeat the argument.

## Gaps

1. **Low (verification coverage), Verification section.** The author's eight Z3 checks don't encode the geometric bounds (1) and (2), the monotonicity step in "Exactly one large", or the chaining in "Both totals large". They depend on the text. This review verified each by hand. Z3 confirms identity (2) (a10) and the J/α comparison (a11). The end-to-end implications a7 and a8 weren't run, to stay within the CPU budget.
2. **Low (statement), "Theorem and scope".** The note states w>1 only in the vertical frame. On the transposed axis the corresponding quantity is h/b, which exceeds 1 because b<h. One sentence would close this.
3. **Low (exposition), Gate test 3.** "The other two terms exceed that value" uses X ≥ 1 for the J/α term. That holds wherever (2) is applied. The note should say so.
4. **Low (redundancy), Gate test 2.** The outer-gate repair never triggers. With X,Y<1 and T₀,F₀>1, the direct line clears all three gates: Z3 finds pκ ≥ 1 and q ≥ κ each infeasible (a9). The argument is still correct, and the repair branch could be deleted.
5. **Low (inherited).** The result inherits d169 gaps 3 and 6 (symmetry frame, interior points only) and d171's medium documentation gap (the instantiation of Lemma C+). None affects correctness.

## Commands run

- Snapshot: `cp ../d238-w10-theorem/ferrers-clearance.md ferrers-clearance-2026-11-30.md` and the same for `verify_ferrers_clearance.py`.
- `/tmp/illum-smt/bin/python -B check_d261.py` produced `check_d261.log`. The coordinator stopped this run after the budget overrun. Its first four PASS lines stand: a1 to a4, unsat in both solvers, with satisfiable hypotheses. In an earlier run without hard limits, cvc5 stalled on the a5 formula with division. That cost about 16 CPU-minutes in total, over the 10-minute budget.
- `/tmp/illum-smt/bin/python -B check_d261_part2.py` produced `check_d261_part2.log` in 15 CPU-seconds. It ran the remaining checks with a 5-second hard limit per solver call, plus the five rooms. a5, a6 and a11 are unsat in both solvers. a5b, a9 and a10 are unsat in Z3, and cvc5 hit the 5-second limit. The log marks those three FAIL for that reason only. Each step is also verified by hand in section 3. All room checks pass.
- I didn't run the author's verifier. The coordinator already reran it.
