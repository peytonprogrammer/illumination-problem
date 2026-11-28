Advances: L1. All 15 reflex corners of R34-base are private for the dark pair S=(2,0), T=(6,0), under the d244 one-sided release rule.

Use the 19 cells in d8-perturbation-test/rooms.json, entry R34-base. Each row gives a physical corner c, a primitive launch vector v at S, and a sign σ. The ray through the released corner takes two primitive steps. Its only intermediate lattice contact is c. For the one-sided check, develop the displacement 2v+(0,σε) from S and take ε down to zero.

| c | v | σ |
|---|---|---:|
| (1,0) | (7,8) | −1 |
| (1,1) | (7,3) | +1 |
| (2,−1) | (−6,−5) | −1 |
| (2,1) | (4,5) | −1 |
| (3,−1) | (−3,−1) | +1 |
| (3,0) | (3,−4) | +1 |
| (4,−1) | (2,−1) | −1 |
| (5,−1) | (3,−1) | +1 |
| (5,0) | (7,−2) | −1 |
| (6,−1) | (4,−3) | −1 |
| (6,1) | (8,−9) | −1 |
| (7,−2) | (13,−10) | +1 |
| (7,−1) | (9,−7) | −1 |
| (7,0) | (9,−4) | −1 |
| (7,1) | (5,−3) | +1 |

**Verification.** The d244 primitive-step tracer supplies the two-step paths. A separate exact rational grid traversal at ε=1/256 verifies each listed side, the midpoint limit c, and endpoint limit T. The crossing order remains fixed for 0<ε≤1/256. At vertical crossing j the unperturbed ordinate is a multiple of 1/|2vₓ|, and perturbation moves it by at most ε<1/|2vₓ|. Thus only original ties can change, and their order depends only on σ. Integer wall reflections preserve the grid and this developed crossing order.

**Implication.** Any set of physical reflexes intercepting every such relaxed route must contain all 15, since each row has singleton support. R34 has only even-even regular sites, so every nonaxial first primitive landing from either mark is a corner. This forces first contacts. It doesn't force the two marks to reach the same reflex in compatible directions in other rooms.
