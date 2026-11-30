# Spin and the dark pair in R22

**Payoff.** If the spin divisor distinguishes the dark endpoints, its branch-point formula gives a finite corner-count test for the proposed nine-reflex obstruction.

**Closest prior attempt.** The outsider report tested arguments using the stratum alone. The periodic-mark note identifies the hyperelliptic involution in rooms. The pointed chart map computes the differential and the endpoint lifts. The test here evaluates a divisor using both actual endpoints. Its inputs are branch points and marked points. It needs neither an orbit calculation nor a height bound. [Outsider report](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d234-route-exploration/outsider.md) · [Periodic-mark note](l1-periodic-obstruction.md) · [Pointed chart map](l1-pointed-chart-map.md)

**Prediction recorded before the calculation.** Write D for half the zero divisor of the differential and P,Q for endpoint lifts. Compare the spin parity and the dimension of sections of D+P−Q. I predict both values agree for the dark R22 pair and a directly visible control in R22. Stop if they agree for every choice of endpoint lifts.

## Result

Both tests give the same values for every distinct interior pair in every strictly simple orthogonal room. The spin parity is odd. The endpoint divisor has no nonzero section. This rules out both tests as explanations for the change from eight reflex corners to nine.

Let r count the reflex corners. The total turning angle gives r+4 convex corners. On the mirror double, these yield quadratic orders +1 and −1, respectively. Lanneau's formula takes the absolute difference of these counts, divides by four, and reduces modulo two. The difference is always four. This checks the parity directly at 20 walls (8 and 12) and 22 walls (9 and 13). [Lanneau, Theorem 4.2](https://msp.org/gt/2004/8-2/gt-v8-n2-p01-p.pdf)

## Calculation with both endpoints

The orientation double has genus g=r+1. Its holomorphic differential vanishes twice over each reflex corner. Let D be the sum of those r distinct branch points. Then the canonical divisor K satisfies K ∼ 2D, and the spin parity is h⁰(D) modulo two. Here h⁰ counts linearly independent sections. [Pointed chart map, section 1](l1-pointed-chart-map.md) · [Kontsevich and Zorich](https://arxiv.org/abs/math/0201292)

Choose a sphere coordinate with all branch points finite. In the model v²=∏(z−aᵢ), the holomorphic differentials are f(z) dz/v with degree f≤g−1. These g monomials are regular at each branch and at infinity, linearly independent, and hence a basis. At a branch, dz/v is nonzero in the local square-root coordinate. Requiring a differential to vanish at the r reflex branches forces f to contain all r distinct linear factors. Since r=g−1, their product spans the space. The resulting differential has zero divisor exactly 2D.

Thus h⁰(K−D)=h⁰(D)=1. At an interior lift P the unique differential just found is nonzero. Consequently h⁰(K−D−P)=0. Riemann–Roch in degree g now gives h⁰(D+P)=1. The effective divisor D+P supplies its unique section up to scale. Its zeros lie precisely on D+P. For any lift Q of a distinct interior target, Q lies outside this support. Imposing a zero there gives h⁰(D+P−Q)=0. This holds for all four source lifts and all four target lifts. The endpoint twist tests a divisor of degree g−1 and need not itself be a spin structure.

## Named control and stopping decision

R22 has dark marks (0,0) and (2,2). The segment from (0,0) to (1/2,0) lies inside its central square. Dilating R22 by four makes the common source and both targets even lattice points. The targets become (8,8) and (2,0). Dilation preserves both the dark pair and the direct segment. Both pairs give spin parity one and endpoint section dimension zero on every choice of lifts. This meets the stopping condition. [R22 theorem and boundary coordinates](../../../preprints/twenty-two-wall/manuscript.tex)

The calculation fixes the invariant before any orbit or height question arises. A room census could not change either value. This conclusion concerns these two specific tests. The universal 20-wall theorem remains open.
