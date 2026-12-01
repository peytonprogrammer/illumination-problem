# Busy-work audit, 2026-12-01

Window: coordinator-log entries 05:21, 07:29 and 08:42 HST, and the eight notes below. Categories follow the 2026-11-30 audit: REAL moves a word, a lemma, or a route decision; BUSY is correct but adds no ledger coverage; WASTE repeats earlier work. All notes are unreviewed. No searches or scripts were run for this audit.

## 1. Verdict per note

| Note | Verdict | Reason |
|---|---|---|
| stacked-hall-certificate.md | REAL | Kills one-pass (d262) for the stacked-hall word with an integer family, and states the exact 33-placement residual list. |
| staircase-band-certificate.md | REAL | Same kill for the staircase band (mask 5964), plus the exact 52-placement residual list. Together these show the blocker spans 3 of 6 open words. |
| mask6623-floor-return.md | BUSY | Lights the family it was built for. Heights are free, but widths are fixed at (2,1,1,2), the values that make both phases trivial. Closes no ledger entry. |
| mask5964-floor-return.md | REAL | The family lighting is busy, but the counterexample room ((0,2,8,9,17), S=(1,9), T=(9,1)) kills "one return suffices". The 07:29 brief had bet on that lemma. |
| mask5964-two-return.md | BUSY | Lights one pair in one room. Its one reusable piece is the bound (r_x+1)(r_y+1) >= n^2 for two thin arms of length n. |
| terminal-return-lemma.md | BUSY | The exact branch test is a tool, but its outputs reprove covered regions: β >= z (earlier vertical comparison) and the m >= 1000 frontier (horizontal identity, d269). The note says so itself. Its stacked-hall output is one named room. It also returned to 8052, which the 11-30 audit said to leave. |
| single-return-criterion.md | REAL | Gives the one parameter-uniform region of the day: 8052, z >= H, dC/H >= abs(w−2A), all widths. It also kills single-return classification with two named misses. Check this region against d263 before counting it (guess: it's new). |
| bbbb/h-attacks.md | REAL (small) | A cheap, clean kill of solvable descent via A_5 on R22, followed by an idle stop. It doesn't touch H(W <= 20), but it cost little and closed a route. |

Tally: REAL 5, BUSY 3, WASTE 0. That's better than 11-30 (7 of 23 REAL), but no T10 word and no ledger placement closed. T10 stays at 2 of 8 words.

## 2. Converging or whack-a-mole?

**Whack-a-mole.** Each light covers the obstruction it answers, and each attempt to generalize produced a new named miss within hours.

| Time | Obstruction | Answer | What the answer covers |
|---|---|---|---|
| 05:21 | 6623 one-pass fails (1-parameter family m) | Floor return (07:29) | Heights free, widths fixed |
| 07:29 | 5964 one-pass fails (family m) | Floor return (08:42) | The same family m only |
| 08:42 | 5964 counterexample: no path with at most one return | Two-return path | One room, one pair |
| single-return note | 8052 equal shoulder misses (4); 6623 general width misses | A different chord in each room | One room each |

Evidence against convergence:

- The required itinerary class grew three times in one day: one-pass, then one return, then two returns. The single-return note concludes that a classification "must allow crossing a terminal mouth more than once".
- Only two results are uniform in the free dimensions (single-return region on 8052, and the β >= z region, which was already covered). Neither is on the stacked hall or staircase band, the words the day targeted.
- The 07:29 claim "one lemma unblocks 3 words" failed at 08:42 on the first room tested.
- Guess, from the phase arithmetic in mask5964-floor-return.md: on 5964 the gate windows widen by about one unit per unit of terminal travel. A wide, low bottom chamber would then need a number of returns that grows with its width over its height. If so, no fixed-k itinerary lemma closes the rank pair, and per-room lighting can't terminate.

What is converging: the residual lists (33 and 52 placements) are finite and exact, and the exact branch criteria (terminal-return lemma, criteria (1) and (2), the two-return clearance test) are the right shape for a uniform proof. The missing piece is the same in every note: an existence argument that picks the windings (and now the return count) as a function of the dimensions.

## 3. Recommendation

**Stop lighting named rooms. Run one decisive hand test on 5964 rank pair (1,6)-(6,1): is the minimum number of returns bounded as the bottom chamber widens at fixed height?**

- Prediction to write first: unbounded, growing like width/(4 x height) (guess above).
- If bounded by a small k, write the k-return version of the two-return clearance test with k chosen from the dimensions. That's one lemma that covers a whole rank pair uniformly, the first ledger entry the method would close.
- If unbounded, the itinerary-by-itinerary ledger method can't close this word. Stop the T10 word route and report to Daniel what a W = 10 theorem would need.

Give the test a dated stop (for example 2026-12-02 12:00 HST). It needs no search: the necessary-condition argument in mask5964-floor-return.md scales by hand.

Housekeeping: d238-w10-theorem/README.md still says "0 COVERED" and shows the 11-27 steps. Update it with the 11-30 closures and today's residual lists before the next brief.
