# d245: chord count near a dark target (coordinator idea, 2026-11-28 09:54 HST, closed at the prior-work check, no run)

Advances: L1 (a legal chord for a same-class interior lattice pair). Nothing here is reviewed.

## Payoff sentence
If a count of chords near a dark target exceeds what eight reflex corners can absorb, it resolves B' (no certificate implies lit) for W <= 20.

## Idea
Fix lattice marks S, T and a length bound L. For x close to S in direction theta, count the chords of length <= L from T to x.
- Identity (my derivation, unreviewed): N_L(T, x) = H_L(T, S) + R_L(theta). H counts honest chords. R counts straight routes through reflex corners whose corner contacts all lie on the side away from theta.
- The mean of N_L(T, x) over the room is exactly pi L^2 / area, because the unfolding from T preserves area.
- For a dark pair H = 0, so every chord near S comes from a one-sided route.

## Reduction (my derivation, unreviewed)
A one-sided route in a rational direction is the rim of a cylinder in that direction on the four-copy unfolding. So:
- "A one-sided route joins S and T" is the same as "lifts of S and T lie on one rim of one cylinder".
- The d244 private-blocker count is a count of corners between S and T on shared rims.
- S and T in one closed cylinder at different heights gives a chord. This is Astra's common-cylinder condition CC.

## Prior work found (closest earlier notes)
- `bbbb/l1-common-cylinder.md`: CC gives a chord at once, but no finite list of directions guarantees CC, even with four reflex corners.
- `bbbb/l1-marked-cusp-frequency.md`: test R(v) is "a start inside a clean cylinder with a swap pole on its rim". The frequency of successful directions is positive exactly when the pair is lit. No area cutoff N0 follows. d180 reviewed it: sound, a restatement.
- `bbbb/l1-swap-pole-averaging.md` (d179): averaging fixes the total number of successful sheet pairs. It gives no lower bound at the specified marks.
- RESULTS.md, cylinder tests (d84) and every-direction limit (d87): whole-room cylinder tests fail in every rational direction on the 12-wall crosses.

## Decision
No test run. The asymptotic count is the cusp-frequency statement, and the exact identity only restates "dark means every nearby chord degenerates". Any count on named rooms would agree with d244 and change no decision. Same-blocker rule: the gap is still a lower bound at the specified pair, and this idea names no new leverage.

## Route close
- Avoidable expense: none worth recording. The idea cost four searches and no compute.
- Surprise worth keeping: d244's one-sided routes are cylinder rims. That places the private-blocker conjecture s >= 3(1 + i) inside Astra's cylinder framework, where R(v) already lives.
- Estimate for the W <= 20 goal: 2-4%, unchanged.
