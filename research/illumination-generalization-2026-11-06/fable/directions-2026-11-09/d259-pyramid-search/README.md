# d259: bounded pyramid search (approved by Daniel, 2026-11-29)

Target: T10, pyramid word LLLLRLLRLR, outside the reviewed region wb <= ud (d172).

## Unrecorded proof found first

Astra's `d238-w10-theorem/mask761-proof.md` (2026-11-28) claims a computer-assisted closure of mask 761. It never reached the records. The coordinator reran `verify_761.py` with cvc5 1.4.2 and `mask761.smt2` with Z3 5.4.1: both return unsat. An Opus review of the mathematics is running (`review.md`, snapshot `mask761-proof.snapshot.md`).

## Mask 761 search (`search761.py`, output `run761.txt`)

For each inner tuple (w,u,h,d,x,z,a,b) with all sizes <= N and wb > ud, the script tests two outer choices: (V,q,f) = (z+1, 1, a+1), and Astra's congruence choice that makes the restricted test exact (t10-pyramid-2.md). Both use the d238 onepass.py sweep.

- Controls: Astra's candidate (24,30,1800; 2,16,5,6; 1,90,4,15) misses vertically and hits horizontally, as recorded. The gap room hits.
- N = 10: 174,340 inner tuples, 0 both-miss. N = 14: 3,503,430, 0. N = 18: 30,722,238, 0.
- Cost: about 19 CPU-minutes of the 60 budgeted.
- Prediction (PREDICTION.md): 5% chance of a find. No find, so the result is consistent with the proof.

## Next

Masks 763, 8051, 6131, 5111 need their own list checkers. Astra is writing `onepass_masks.py`; the coordinator will run the same bounded search with the remaining budget.

## Review result (2026-11-29 07:35 HST)

`review.md`: SOUND WITH GAPS. No mathematical error. The coordinator reran `review_checks.py` (needs the z3 and cvc5 Python packages): 27 PASS, 0 FAIL. Mask 761 is closed.

## Four-mask search (2026-11-29 08:01 HST, `search_masks.py`, output `runmasks.txt`)

Astra's `onepass_masks.py` self-test passes (one hand control per mask). Every integer placement of S and T in the residual cells was tested, including placements inside wb <= ud.
- Gaps 1 to 5, all four masks: 0 both-miss among 29.4M placed rooms.
- Mask 763, gaps 1 to 6: 0 among 10.9M.
- Mixed scales, gaps in {1,2,5,13}, masks 763, 6131, 5111: 0 among 48.1M.
- Cost: about 33 CPU-minutes. The d259 total is about 52 of the 60 budgeted, so the search stops here.
- Predictions were 15% (763, 6131, 5111) and 3% (8051). No find.

Conclusion: no room in the pyramid word with small or mixed-scale gaps defeats both one-pass lists. That points to proofs, not counterexamples, for the three open masks.

## Mask 8051 review (2026-11-29 16:42 HST)

`review-8051.md`: SOUND. Coordinator rerun of `review_8051_checks.py`: 26 PASS, 0 FAIL. Mask 8051 is closed.

## Pyramid word closed (2026-11-29 19:49 HST)

Opus reviews: `review-763.md` SOUND WITH GAPS; `review-6131-5111.md` SOUND for both masks. Coordinator reruns: 763 checks all pass (45), 6131 and 5111 checks 50 PASS, 0 FAIL; all three certificates unsat in Z3 and cvc5 with generators matching the stored files. With 761 and 8051, every residual pair type of LLLLRLLRLR is closed.
