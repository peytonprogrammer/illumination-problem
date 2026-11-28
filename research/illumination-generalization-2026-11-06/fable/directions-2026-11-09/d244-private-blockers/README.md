# d244: private blockers of dark pairs (2026-11-28 09:11 HST)

Advances: L1 (test of a proof shape: a packing bound). No lemma is claimed. Daniel: "keep testing".

## Idea

Release one reflex corner c: a ray that reaches c continues along either one-sided limit of nearby rays. c is a private blocker of a dark pair when releasing c alone gives a chord. Bound under test: s >= 3(1 + i), where s is the number of private blockers and i the number of interior endpoints. For an interior pair that reads r >= 9. Predictions and the payoff sentence are in PREDICTION.md, written before the run.

## Result (`blockers.py`; the 46 certificate-dark pairs of d242 plus the 10-wall staircase; P, Q <= 12, 10 steps)

| r | Interior endpoints | Pairs | Private blockers s | Bound 3(1 + i) |
|---|---|---|---|---|
| 3 (staircase) | 0 | 1 | 3 | 3 |
| 4 | 0 | 8 | 4 | 3 |
| 6 | 1 | 4 | 6 | 6 |
| 9 | 0 | 11 | 6 to 9 | 3 |
| 9 | 1 | 22 | 7 to 9 | 6 |
| 9 (22-wall room) | 2 | 1 | 9 | 9 |

All three predictions held. The 22-wall count matches d87 and Astra's replay (9 of 9), under a different release rule.

Structure in the three smallest rooms (staircase, the 16-wall room, the 22-wall room): every reflex corner is private through a two-step route. One primitive step takes S to the corner, and one more takes the corner to T.

## What it means

- The packing bound survives. It is tight in the smallest room of each type.
- The test is weak away from the smallest rooms: no example has many spare corners, so the bound was never close to failing there.
- No mechanism yet. Nothing shows that a dark pair must have even one private blocker. Two-step routes can't be the general source: cert-b-short-steps.md gives lit pairs where every chord needs more than M steps.
- Next question (sent to Astra, one paragraph): do the lit points near a dark T come from chords of bounded length? If yes, every dark pair has one-sided routes through corners, the first necessary condition for darkness that doesn't use the fold. If no, the packing shape is dead.

Cost: under 1 CPU-minute. Avoidable expense: none.

## Astra's answer and route close (2026-11-28 09:14 HST)

- For the 22-wall room and the staircase: yes, bounded. One consistently one-sided route lights an open half-disc at T. The affine subgroup that fixes the endpoint lifts has a finite-index derivative group, its action on directions is minimal, and finitely many images of the half-disc cover a punctured disc. So one one-sided route suffices (her argument, unreviewed).
- For an arbitrary dark pair: unknown. The shortest chord lengths could diverge as T' tends to T, and a bounded limit could meet several corners, which leaves a further step to a private blocker.
- Route closed under the same-blocker rule. The missing step is again a statement about an arbitrary dark pair that doesn't use the fold. The bound s >= 3(1 + i) stays on record as an untested-away-from-minimum conjecture.
- Surprise worth keeping: one one-sided route through corners lights everything near T except T.
