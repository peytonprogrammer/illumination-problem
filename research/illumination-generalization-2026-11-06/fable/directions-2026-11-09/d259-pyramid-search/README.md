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
