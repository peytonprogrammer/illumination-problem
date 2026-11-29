# d251: review of fp-22-uniqueness.md (R22 is the unique 22-wall FP room, no enumeration)

Opened 2026-11-28 16:26 HST. Opus review, closed 2026-11-28 19:09 HST.

- Payoff: if the proof holds, the whole certificate theorem (at least 22 walls, R22 unique at 22) needs no census. If it fails, uniqueness keeps its d9 dependency and the write-up says so.
- Prior work: d9 census and d52 fold enumeration give uniqueness by computation. d250 reviewed the threshold proof this note builds on: SOUND.
- Cheap test first: none can change the decision. R22 is the only example, and d250 already confirmed its data (k = 3, m = 5, z = 3, q = 2).

## Verdict

- (i) k = z = 3 and m = 5: SOUND.
- (ii) Forced edge-involution structure: SOUND, two one-line justifications missing.
- (iii) Forced geometry and uniqueness: SOUND WITH GAPS (fixable).
- No High. One Medium: the sentence "The two copies are reflections across that wall" gives a reason that doesn't exclude a translation by one unit. The repair is the direction rule from the threshold proof: the label-preserving map flips an axis exactly when corresponding cells differ in that coordinate's parity.
- Script checks re-run by the coordinator: see `rerun.log`. The gluing check builds the reflection in, so it doesn't test the Medium step.
- Scope note: the script checks every labelled choice of the two off-parity edge involutions (48 gluings). That is a check over labelled trees on five labels, not a room enumeration.

## Route close

- Avoidable expense: the first run died on a network error before writing anything. Resumed once.
- Surprise: none.
