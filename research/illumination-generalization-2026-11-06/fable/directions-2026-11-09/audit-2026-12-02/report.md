# Busy-work audit, 2026-12-02

Independent subagent audit, saved by the coordinator. Window: Astra 3's 11 notes in `qclass-closure/bbbb/` dated 2026-12-02 15:56 to 2026-12-03 04:03. Categories follow the 12-01 audit. All notes are unreviewed. `fractional-staircase-check.py` reran: 10 of 10 rows pass. Line numbers refer to `d70-writeup/RESULTS.md`.

## Verdict per note

| Note | Verdict | Reason |
|---|---|---|
| rh-filling-5964.md | BUSY | Lights a 5964 family in h and w with fixed gates and offsets; bounds nothing for the general chart. |
| 5964-outer-wall-obstruction.md | REAL (small) | Uniform necessary condition Aq <= 4BH on an open part of chart (1,6)->(6,1). |
| single-direction-incidence.md | BUSY | Proposed identity proved only in a prime square; its value is the kill test it states. |
| three-square-incidence-test.md | REAL (small) | Kills that identity on a 6-wall L. |
| primitive-comb-separator.md | REAL (small) | Kills the long-cycle sufficient condition for G1 on an unbounded S_n family at W = 20. |
| different-parity-primitive-obstruction.md | REAL (small) | Lit G1 pairs can need unboundedly many primitive steps; isolates the wall-normalized residue (g = 1). |
| four-sign-steering.md | REAL | The one room-uniform lemma: four congruences plus two inequalities light a pair. Partial progress on G1 (649), the different-parity half of H (1990). |
| comb-height-twist-rule.md | BUSY | One comb with fixed mouths. |
| comb-off-center.md | BUSY | Same comb, outer heights free. |
| comb-inner-roofs.md | BUSY | Inner heights free; the note itself sets the family aside. |
| fractional-staircase.md (+ check.py) | BUSY, borderline WASTE | One 46-wall room; singleton supports repeat corner-support.md (884, d87); straightening repeats d118 (1055). |

Tally: REAL 5 (1 full, 4 small), BUSY 6, WASTE 0. The comb family isn't a T10 word or a necessary case of H.

## Fractional cover

An LP restatement of the goal, not new leverage. Weight 1 on every reflex corner is a cover of weight r, so "cover >= 9" for every dark pair implies r >= 9 and W >= 22: the whole W <= 20 problem without the certificate structure d250 uses (1736-1748, 1981-1990). The method repeats the R22 blocking set (884, d87) and d118's missing room-independent bound (1055). The refuted single-fixed-corner converse (949-951) is its weight-1 case. No known dark pair has r <= 8, so the test can't decide anything.

## Recommendation

Redirect Astra 3. Stop the comb, fractional-cover, and 5964 named-family lines. Send four-sign-steering.md to independent review. If it holds, give one dated brief on G1's wall-normalized residue (d_x = d_y = 1, different parity), starting with a written kill test and prediction, and no named-room lighting. If no lemma can close the residue, stop.
