# d248: census of scaled rooms (2026-11-28 14:53 HST; approved by Daniel, "ok go")

Advances: none of L1 to L4. It tests the goal statement past the census frontier. COMPUTED, not reviewed.

## Result

No dark interior pair. Every same-class pair of interior fine-lattice points is lit in every stored room scaled by 2 and by 3.

Scope: the 12,802 rooms of the d9 `c3_le12` subset (W <= 22, area <= 12). That subset isn't every W <= 20 room of area <= 12. Scaled areas reach 48 and 108. Marks: interior points only.

| Scale | Pairs | Lit by a two-step chord, P, Q <= 12 | Lit within 6 steps, P, Q <= 12 | Lit at P, Q <= 40, 12 steps | Open |
|---|---|---|---|---|---|
| 2 | 1,212,101 | 1,210,557 (99.87%) | 1,544 | 0 | 0 |
| 3 | 7,945,770 | 7,787,989 (98.01%) | 157,703 | 78 | 0 |

Pairs at W <= 20: 1,206,437 at scale 2 and 7,908,600 at scale 3, all lit. Per-wall counts: `s2.tally.tsv`, `s3.tally.tsv`. The 78 hardest pairs: `s3.hard.tsv`.

## Checks

- Control: the 22-wall room at scales 1, 2 and 3. Its dark pair stays open at each scale, and no other pair does.
- Independent replay (`verify.py`): exact ray casting against wall segments, with no cell stepping. 48,588 witnesses at scale 2 (every 25th room), 80,130 at scale 3 (every 100th room), and all 78 hardest pairs: 128,796 replayed, 0 failures.
- Ray caster alone on the 22-wall dark pair: 0 hits in 3,920 directions (P, Q <= 40, 12 steps).

## Predictions

| Prediction | Outcome |
|---|---|
| S1 (95%): no dark interior pair at W <= 20 | Held |
| S2 (60%): at scale 3, at least 1% of pairs have no two-step chord with P, Q <= 12 | Held: 1.99% |
| S3 (70%): some pairs stay open after (40, 12) | Failed: none stayed open |
| S4 (50%): no dark interior pair in the scaled 22-wall rooms | Held |

## What it means

- The goal statement survives its first broad test past area 21: 9,115,037 pairs at W <= 20, areas up to 108.
- It is a thin slice: every side length is a multiple of the scale. It says nothing about rooms with coprime side lengths.
- Two-step chords still explain 98% of lighting at scale 3. The regime where they fail needs much larger scales (cert-b-short-steps.md uses 1155).
- No proof step follows. The estimate for a proof of the W <= 20 goal stays at 2-4%.

## Route close

- Closed. Cost: about 20 CPU-minutes with reruns and replay. Scripts: `scaled.py jobs skip N prefix`, `verify.py jobs skip N every`.
- Avoidable expense: one rerun of both scales to log the hardest pairs. The first version logged open pairs only.
- Surprise worth keeping: nothing stayed open, although an earlier half-integer run left 117 pairs undecided at its time cap (RESULTS.md, G2). The per-source trace with early exit is fast enough for scale 5.
