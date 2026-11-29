# d250: review of fp-sharp-area.md (census-free 22-wall threshold for FP certificates)

Opened 2026-11-28 16:19 HST. Opus review, closed 2026-11-28 16:26 HST.

- Payoff: if the proof holds, "an FP certificate needs at least 22 walls" stands without the d9 census, and Astra's next step (uniqueness at 22 walls) has a sound base. If it fails, that step stops.
- Prior work: d240 (review of cert-a, canonical partition), d217 (review of dark-implies-fold, local count), `fold-converse.md` (four-block exclusion), `fp-certificate-theorem.md` (n ≤ W − 4, with census).
- Cheap test first (mine): 3n ≤ 5r on the stored FP dark rows of `full-d237.rows.tsv`. Prediction: holds. Result: 4 of 4, all R22 at equality (45 = 45). Weak: one room.
- Snapshots of the reviewed notes are in this directory.

## Verdict

- (i) A proper certificate forces z ≥ 3: SOUND.
- (ii) n ≤ 5r/3: SOUND.
- (iii) r ≥ 9 without the census: SOUND.
- No High or Medium findings. Six Low wording fixes, listed in `review.md`.
- Script checks re-run by the coordinator: SAME (`rerun.log`). R22 gives k = 3, m = 5, z = 3, q = 2, n = 15, r = 9. In 20 hand-written rooms, all 18 two-cell block systems come from a reflection or half-turn of the room.
- Not re-checked: the darkness theorem and the canonical partition (d240), and uniqueness at 22 walls.

## Route close

- Avoidable expense: none found. The cheap test could only confirm on one room, so the review carried the weight.
- Surprise: none. The reviewer notes one unused claim in the m = 3 case.

## After the review

Astra edited `fp-sharp-area.md` at 18:27 PST to apply the six Low fixes, and the note now cites d250. The review covers the snapshot in this directory. The coordinator read the word diff: the edits match the reviewer's repairs (local observation for the adjacent-parity exclusion, σ² = identity, half-turn excluded explicitly, z = 4 and m = 6 at equality). The edited text has no second review.
