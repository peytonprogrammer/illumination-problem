# d244: private blockers of dark pairs (written 2026-11-28 09:08 HST, before any run)

Advances: L1 (test of a proof shape: a packing bound). No lemma is claimed.

Idea. Release one reflex corner c: a ray that reaches c continues along either one-sided limit of nearby rays (straight when it grazes, or a bounce off the face on the solid side; the two bounces when it hits head-on). c is a private blocker of a dark pair when releasing c alone gives a chord. Every chord of the released room passes c and no other corner. If a dark pair always has at least 3(1 + i) private blockers, where i is its number of interior endpoints, then a dark interior pair needs 9 reflex corners.

Payoff sentence. If the bound s >= 3(1 + i) holds on every dark example, the goal has a local form ("each interior endpoint forces three more private blockers") and Astra gets one theorem-level question. If one example has fewer, the packing shape is dead.

Prior work: d87 corner-support.md and Astra's tr-split.md follow-up count private blockers for the 22-wall room's interior pair only (9 of 9). Astra: "a universal lower bound on the size of such sets remains open". The wall-mark dark pairs of d242 are new examples.

Scope: the 46 certificate-dark pairs already found in d242 (named rows), plus the 10-wall staircase. No new room list. Bounds P, Q <= 12, 10 steps.

Predictions:
- B1 (85%): the 22-wall room's interior pair has s = 9, matching d87.
- B2 (80%): in the 10-wall staircase and the 16-wall room, every reflex corner is private (s = 3 and s = 6).
- B3 (60%): s >= 3(1 + i) on every example.
Stop result: one example with s < 3(1 + i) closes the route.
