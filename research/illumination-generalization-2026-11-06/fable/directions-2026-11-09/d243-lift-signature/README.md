# d243: lift signature of interior pairs (2026-11-28 08:56 HST)

Advances: L1 (test of a proof shape; the shape failed). No lemma is claimed. Daniel's request: keep thinking of new ideas from first principles.

## Idea

A chord from S to T has a type: the parity of its bounces off vertical walls and off horizontal walls. The four types are the four lifts of T on the 4-copy unfolding. A room pair is dark when all four lifts are dark. Question: does darkness arrive one lift at a time below 22 walls, with a cost in reflex corners per lift? Predictions and the payoff sentence are in PREDICTION.md, written before the run.

## Result (`lift_sig.py`, existing lists only, bounds up to B = 100, K = 20)

| List | Interior same-class pairs | All four lifts reached | 1 unreached | 3 unreached | 4 unreached |
|---|---|---|---|---|---|
| d9 subset c3_le12 (W 8 to 16) | 366 | 364 | 2 (W = 12) | 0 | 0 |
| d237 embedded (W 22 to 26) | 62,303 | 62,297 | 3 (W = 24) | 2 (W = 24) | 1 (the 22-wall room) |

"Unreached" means no chord of that type at B = 100. It is proved dark only where a cause below applies.

Every pair with an unreached lift has one of two causes:
- **Half-turn midpoint (5 pairs, signature 1110).** The room has a half-turn symmetry that exchanges S and T, and the unreached lift is the odd-odd type. This is the midpoint lemma (RESULTS.md 3.13, d69). The canonical partition has one block, so no fold explains it.
- **Fold by quadrant (2 pairs with 3 unreached lifts, and the 22-wall room).** Label each of the four cells at a mark by its block in the canonical partition. In both W = 24 pairs, S reads [2,1,6,5] and T reads [5,6,1,2]. The block sets are equal, so the pair has no certificate in the d239 sense, and it is lit. Yet three lift types pair every S cell with a T cell in a different block, and those three are the unreached ones. The fourth type pairs equal blocks and is lit.

## Predictions

- S1 held: W = 12 rooms have a dark lift.
- S2 held: 0000 occurs only in the 22-wall room.
- S3 failed: 1 dark lift at r = 4, 3 at r = 10, 4 at r = 9. The count of dark lifts doesn't grow with r.

## What it means

- The per-lift counting shape is dead (stop rule in PREDICTION.md).
- Lift darkness is rare: 8 of 62,669 pairs outside the 22-wall room, all explained.
- The d239 certificate ("block sets disjoint") is coarser than what the fold forbids. The fold forbids by quadrant. "Dark exactly when certificate" stated on lifts needs two causes: fold by quadrant, and the half-turn midpoint.
- What if not: a pair could lose three lifts to the fold and the fourth to a midpoint. It would be dark with overlapping block sets, so the d239 statement would be false for it. None exists on the tested lists. The older certificate kinds (Par, Cut, Rig; d52) may already cover it; asked Astra for the closest note.

## Route close

Closed the same day. Surprise worth keeping: the quadrant rule. Avoidable expense: none (5 CPU-minutes).

## Astra's answer (2026-11-28 09:01 HST) and my replay

- **The by-quadrant rule is false as a rule.** Room: the d242 staircase reflected across x = 0 and y = 1 (20 cells, 28 walls). S = (−1,1), T = (1,1), direction (1,4). The chord passes T, reflects at the wall point (2,1) and returns to T. It leaves S through a block-8 cell and arrives through a block-6 cell. My tracer and partition reproduce this. So the two W = 24 pairs fit the rule by observation only; it isn't a certificate.
- **The midpoint cause needs a forbidden midpoint**, not only the symmetry (her example: the square [0,4]², (1,1) to (3,3)).
- **Mixed fold-plus-midpoint darkness:** not excluded, not exhibited.
- **Area is settled for it anyway (her claim, unreviewed):** any nontrivial canonical quotient forces n ≤ 2r = W − 4, even when the marks have equal images. At W ≤ 20 that is area ≤ 16, inside the census. So the mixed case can't be a gap for the goal.
