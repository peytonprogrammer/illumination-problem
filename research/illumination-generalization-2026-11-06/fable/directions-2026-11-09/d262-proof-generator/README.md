# d262: one-pass certificate generator

Payoff: if the generator closes residual position types without hand witnesses, the remaining six W = 10 words need far less of Astra's time per word.

## Result

The generator reproduces the mask 761 closure from Astra's four necessary inequalities alone. It found 7 vertical witnesses (her hand proof uses 8). The relaxed linear certificate `mask761-gen.smt2` is unsat in z3 5.4.1 and cvc5 1.4.2. The loop took 52 s.

On the mask 5111 finite remainder (7 inequalities from d259/mask5111-rounding.md), the loop stopped at iteration 6. The z3 nonlinear counterexample query timed out at 60 s with 2 vertical and 4 horizontal witnesses. 5111 is already closed by Astra's certificate; this run only tests automation.

## Predictions (PREDICTION.md) against outcomes

| Prediction | P | Outcome |
|---|---|---|
| Engine agrees with onepass.py | 85% | Yes. 0 mismatches over 400 hit lists for 761 (`cross.log`) and 200 for 5111 against onepass_masks.py (`cross5111.log`) |
| Closes 761 with a finite witness set | 70% | Yes, 7 witnesses (`cegar761-simple.log`) |
| Closes another d259 remainder without hand help | 50% | No within budget. Blocker: nonlinear counterexample query at 12 gap variables |

Budget: about 16 of 20 CPU-min.

## How it works

`gen.py` takes a room as cells on a gap grid with marks S and T on grid points. For each axis it builds the strips between S and T and classifies each gate as shared floor, shared roof, or neither. A witness fixes the winding at each gate and the target image. Its hit condition is a list of strict bilinear margins in (x gaps) × (y gaps). `Axis.hits` enumerates every hitting witness at a rational room exactly. `cegar` alternates a relaxed linear check (product XᵢYⱼ replaced by a positive variable; linear constraints multiplied by every opposite gap) with a z3 query for a room where all current witnesses miss.

## Surprise and avoidable expense

- Surprise: choosing the largest-margin witness diverges (55 witnesses, windings to 57, `cegar761.log`). Choosing the smallest total winding closes in 7 steps.
- Avoidable expense: the first 761 run used 7 CPU-min on that selection rule. A smallest-winding default would have saved it.

## Next lever for 5111 and later words

Replace the z3 nonlinear oracle. Candidates: project the relaxed linear model to a nearby real room, or fix the transverse gaps and solve the linear travel problem. Random sampling of rooms inside the region is a parameter search and needs Daniel's approval.

## Reproduce

```sh
/tmp/illum-smt/bin/python -B test761.py cross 200
/tmp/illum-smt/bin/python -B test761.py cegar v
/tmp/illum-smt/bin/python -B test5111.py cross 100
```
