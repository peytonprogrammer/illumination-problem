SOUND

# Review of snapshot-threshold-uniformity.md (sha1 bce918abbed0590e4233d16c29b4590a71a3cec7)

The reviewer checked the snapshot hash before reading. The live copy had the same hash at review time.

The claim holds as stated. Every inequality checks with exact arithmetic. Each step of the construction was replayed on named rooms with an independent physical billiard. The gaps below are all low severity. None changes the verdict.

Evidence in this directory:

- `arith.py`, `arith.log`: exact Fraction checks of every constant the note cites (28 checks, all OK).
- `replay.py`: an independent exact billiard on the 10-vertex polygon, plus the note's three recipes coded from the text.
- `cases.py`, `cases.log`: 10 named rooms, one ray each, plus 3 control rays. All pass.
- CPU: about 70 seconds in total, including reruns.

## Setup the reviewer used

Downward height is measured from y3. The left chamber is [x0,x1] x [y1,y4]. The middle column is [x1,x2] x [y1,y3]. The right rectangle is [x2,x3] x [y0,y3]. The extension is [x3,x4] x [y2,y3]. This matches the d169 rows `#.../####/###./..#.`.

In developed units (w = R = 1):

- The near wall is open for heights within h of an even integer. Its reflex corner is at distance h.
- The far wall is open within h - d/R of an even integer. Using h is conservative.
- Odd integers are the two convex floor corners.
- The roof y3 runs straight from x1 to x4. The floor y1 runs straight from x0 to x2. So (x1,y1), (x2,y3) and (x3,y3) are not vertices. A gate crossing at F = 0 or E = h is a legal wall contact.

The note uses exactly these facts.

## Findings

1. **Shared equations and rounding (1): correct.** f + De - 2hi equals E + cs - 2hi with E = h + b(s - alpha). Solving F + ue = d with i rounded to the nearest (f + Dd/u)/(2h) gives |e - d/u| <= h/(D+u). Then F = d - ue, so |F| <= hu/(D+u) < h. The target equation holds exactly. The replays assert F + us = Z modulo 2 in exact arithmetic.

2. **Large denominator, small residue: correct.**
   - |e| < 17h/q, and b|e| + h/8 < (17/64 + 8/64)h < h.
   - Since q < u < 2q, the only integer center is j = q. It is odd, so it is the floor.
   - Other centers are at least Q away from every integer. The residuals stay within 16h, and Q > 64h.
   - Replays T1 (Delta = 0, a grid boundary) and T2 pass. T2 tunes c so that e = 0 and F = 0. The uncut ray then hits the far floor corner exactly at j = q (control confirms). The traced ray reaches T first, at travel 2q - u, after 6 side contacts. That is the note's truncation.

3. **Large denominator, large residue: correct.**
   - The class switch 2j0 - u gives residual 2Q - Delta, since 2 j0 s0 = -2Q + 4m.
   - The two distances to the preceding dangerous contact add to 2q. Neither equals q because u is not an integer.
   - The travel window (2b(K+1), q(K-1)/2) has length above q(15K - 17)/32 > 2q. It gives 2h/q < e < h/(2b).
   - The case analysis by center type is complete: integer, one step above, one step below (roof or floor), and two or more steps away.
   - Replays pass for T3 (Delta = Q/2), T4 (Delta = Q exactly, the other grid boundary) and T5. T5 is designed so that the switched class has F = h/4 and residual exactly Q at the floor-type contact j = 846. The uncut ray hits the near floor corner (control confirms). The traced ray reaches T at 2j - u, after 843 side contacts.

4. **Half-period reference: correct.**
   - E = h(1+v) is in (h, 2h).
   - D/b is in [1.0645, 1.1034], so there is at most one seam.
   - The three lower bounds are exact: 4v0/b >= 1/(2b) > 5/32, then -2 + 9/4 - (6/5)/8 = 1/10, then 1/4. The slope D/b + 4/b < 2.58 < 3, and 3/64 is below all three.
   - The window bounds also hold: |f1| < 875h < 1100h, and e < 257h.
   - The travel window length exceeds d/(512 * 257^2 h) = 147.9 at h = 1e-12. Two step-4 members fit, and at most one gives F + 2e = 0.
   - Contact parity checks: odd contacts sit at half-integers. Contact 2 is the floor. From contact 4 on, the residual is in (h, 1/8).
   - Replays pass for T6 (alpha > 1/2), T7 (alpha < 1/2, the reflected source image), T8 (alpha = 1/2), and both seam branches. T9 forces the seam at v0 = 1/2. T10 forces it at v0 = 1/32.

5. **Reference choice: correct.**
   - N = floor(1/(256h)) >= 1/(512h).
   - p/q = 1/2 gives |alpha - 1/2| <= 1/(2N) <= 256h.
   - Otherwise 1/(4q) < 1/131072 forces q > 32768.
   - In the even-p repair, p' is odd because q is odd. The determinant is 1, and q' is in (N, 2N].
   - Then |s0 - alpha| <= 2/(qN) <= 1024h/q < h/32, so b|s0 - alpha| < h/8. Also q <= 2N <= 1/(128h) < 1/(64h), and 64b < 199 < 32768.
   - `cases.log` runs this step at h = 1e-13 on five alpha values. It covers the odd-p, even-p (adjusted, q' = 39062578123) and half-period branches. The large-denominator and half-period recipes then pass all their internal assertions there. A ray replay at that size is not feasible (u is up to 7.8e10), so those runs are arithmetic only.

6. **Ray legality: confirmed.** The physical tracer (`replay.py`) hits no vertex before T in any case. It crosses x1 once and x2 once. It never passes x3. It is independent of the note's unfolding. A control ray with slope + 1e-9 in room T1 misses T.

7. **Arbitrary relative rates: confirmed.** The hypotheses fix only b, c, a, t, h and alpha, with constant bounds. The five vanishing gaps enter as follows:
   - rho enters only through alpha.
   - tau enters only through t.
   - The split d of H never enters, because h is used for both openings.
   - The source abscissa x_S - x0 never enters, because the ray never reaches x0.
   - The extension width never enters.

   No step assumes one gap is bounded below by a multiple of another. The case split is by the arithmetic of alpha and the target residue, not by rates.

8. **Neighborhood statement: precise enough.** b, c, a, alpha, t and h are continuous functions of the normalized refined gaps wherever w, R and B are positive. The box is defined by strict inequalities, so it is open in each gap simplex. It contains every configuration near the recorded limit (3, 1/4, 2/159, 1/2, 0, 0), in any placement nearby. All such configurations are above the shoulder. The recorded frontier enters the box only for m above about 5e11 (`arith.log`).

## Gaps (all low severity)

- **Low, "Claim" paragraph 3 and README "Required neighborhood lemma".** The note states the region in ratio coordinates. It doesn't give an explicit sup-norm radius eta in the README's normalized-gap metric. Existence follows from continuity (finding 8). An explicit eta, or the sentence "the box is open in each gap simplex", would make the cover table's union with K(12) mechanical.
- **Low, Large target residue, last paragraph, and small residue "formal continuation retraces".** The truncation rests on a fact the note never states. Point reflection through the corner image maps the target image at travel u to a target image at travel 2j - u on the same developed line. The truncation is correct, and replays T2 and T5 confirm it. One sentence would make the step self-contained.
- **Low, Half-period section, first line.** The note reuses v for the window parameter, while v = h - b alpha is the source image in "Shared equations". Q = 1/q also clashes with Q, the reduced denominator in orthoconvex-8052.md. This is a readability issue only.
- **Low, "Choose a target image Z ... nearest signed residue Delta in [0,Q]".** At Delta = Q, both representatives +Q and -Q are nearest. The proof works with either, but an implementation with a fixed tie rule can return -Q for both sign pairs. The reviewer's first implementation did exactly that. A remark would help.
- **Informational, constant 1e-12.** The binding step is the half-period travel window. In the worst case (e_c near 256h) it needs h < 1.85e-11. The large-denominator lemma has no absolute bound beyond h < 1/(64q). The note says the constant isn't optimal, which is accurate.

The "What fails in the earlier threshold" section is commentary and isn't load-bearing. It matches first-return-winding.md. The reviewer didn't check the perpendicular-passage remark beyond confirming that the linked file exists.

## Uncovered configurations

The box and K(12) leave these configurations uncovered (examples, not a full list):

1. **The author's example.** A mark approaches an outer wall while h stays bounded away from 0. For example, tau goes to 0 at H/R = 1/100. Such configurations leave K(12) and never enter the box.
2. **The intervening layer.** Configurations with h >= 1e-12 and some normalized gap below 1/12 are uncovered. This includes the recorded frontier for 1000 <= m < about 5e11. README identity (2) lights that sequence and an open set around it, but no face collar.
3. **The target sliding into the lower-left corner of the right rectangle while the passage pinches (a goes to 0).** The half-period step needs d = t + a/2 > 1/200. cover-table.md (written after the snapshot) records this as the first UNCOVERED row, (I={1,4}, J={1,3,4,6}).
4. **Other surviving ratios on the same face type.** Examples are alpha near a small-denominator rational other than 1/2 (such as 1/3, 2/3 or 1). There, the reference step has no q > 64b alternative. Also uncovered are b, c or a outside the box, and t >= 0.01 (d < 1/8 is used).
5. **Every other boundary face**, in all three placements. cover-table.md counts about 4,000 face labels per placement.

## Prior work

No earlier note proves this claim or contradicts it.

- **first-return-winding.md** is the fixed-data, nonuniform version.
- **endpoint-offsets.md** shows that no fixed terminal-reflection bound works. That is consistent: here the terminal travel grows like 1/h.
- **README.md** (horizontal identity) lights the frontier sequence only.
- **orthoconvex-8052-short-winding.md "Frontier"** defeats only the short-width guarantee. It states that it proves no joint miss.
- **d263** rules out one-pass chords. This ray reverses both components, so it isn't one-pass.
- **8052-reversing-gap-certificate.md** in qclass-closure claims no result.
- **No dark configuration** is recorded anywhere inside the box.
