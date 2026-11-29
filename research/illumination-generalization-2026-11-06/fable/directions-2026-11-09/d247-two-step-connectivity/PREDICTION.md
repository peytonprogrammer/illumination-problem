# d247 predictions (written 2026-11-28 14:21 HST, before any run)

Advances: L1 (the connectivity half of Astra's split in bbbb/tr-split.md). No lemma is claimed.

Setting: tr-split.md splits "no certificate implies lit" (E = P) into transitivity (E = E*) and connectivity (E* = P). E is lighting, P is equality of block sets on the canonical partition. The census shows E = P on its rooms, so both halves hold there.

Question: do chords of exactly two primitive steps already generate P? Write E2 for pairs joined by a two-step chord and E2* for its transitive closure. E2 is the simplest chord: one step to an off-class regular point, one step on.

Payoff sentence: if E2* = P, connectivity becomes a statement about one conjugate of one generator at a time, and it changes the decision to hand Astra transitivity as the single open lemma. If E2* is smaller than P, the failing rooms name the obstruction.

Prior work: tr-split.md says connectivity by local two-unit edges "needs a geometric theorem across necks" and gives no test. per-class-converse.md defines the closure of the per-direction relations. d61 Lemma FC works one state at a time. cert-b-short-steps.md shows E needs unbounded step counts. None of these tests E2*.

Scope: tracing on existing lists only. All 12,802 rooms of c3_le12 (W <= 20, area <= 12) and every 20th line of the d237 list (W = 22 to 26). Marks: interior and smooth wall points, as in d242. No enumeration.

- N1 (65%): with P, Q <= 12, E2* = P on every room and class tested.
- N2 (70%): with P, Q <= 2, E2* is smaller than P on some rooms.
- N3 (60%): if N1 fails, it fails on under 1% of rooms.

Stop result: E2* smaller than P on more than a few percent of rooms at P, Q <= 12. Then two-step chords are the wrong generators and the route closes.

## Second stage (written 2026-11-28 14:23 HST, after the E2* run, before the diameter run)

Same scope. Direction bound 40 throughout.
- D1 (70%): some lit same-class pairs have no two-step chord, so E2 is smaller than E on these rooms.
- D2 (60%): the E2 graph has diameter at most 3 in every class.
