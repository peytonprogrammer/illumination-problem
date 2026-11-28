# d246 predictions (written 2026-11-28 11:57 HST, before any run)

Advances: L1 (mechanism for the packing bound s >= 3(1 + i) of d244). No lemma is claimed.

Payoff sentence: if private blockers split evenly over the three parity classes other than the class of S, it resolves where the 3 in the bound comes from, and it changes the decision to brief Astra on a per-class lower bound.

Prior work: d244 counts blockers, not their classes. d239 FP certificate: the quotient moves of the other three classes have no 2-cycles. d243: lift types. RESULTS.md has no per-class blocker count (grep "private", "per class").

Scope: the 46 certificate-dark pairs of d242 and the 10-wall staircase. P, Q <= 12, 10 steps. No enumeration.

- K1 (80%): no private blocker lies in the parity class of S and T.
- K2 (60%): in the three smallest rooms (10, 16, 22 walls) the blockers split evenly over the other three classes: 1/1/1, 2/2/2, 3/3/3.
- K3 (50%): on all 47 pairs, each of the other three classes holds at least 1 + i private blockers.
- K4 (50%): each released chord has the corner at its midpoint step, and each corner releases one lift type only.

Stop result: if K2 fails, or K3 fails on more than a few pairs, close the route. The class split then explains nothing.

## Second stage (written 2026-11-28 11:58 HST, after the K1-K4 run, before the K5 run)

Derivation that prompted it: under the certificate, an off-class move acts on the blocks of the canonical partition with cycles of length 1 or 3. A 3-cycle of blocks of size k holds k reflex corners. So the blockers should be the reflex corners whose three cells lie in three blocks.

- K5a (95%): every private blocker is an off-class reflex corner whose three cells lie in three different blocks.
- K5b (60%): the converse holds too, so s equals the number of such corners.
- K5c (70%): in the three smallest rooms the block size is 1, 2, 3 and the block count is 5.
