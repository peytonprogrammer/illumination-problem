# d252: does the affine group move any pair of regular lifts to any other?

Written 2026-11-28 21:22 HST, before any run.

## Question

`bbbb/primitive-stabilizer.md` defines M, the permutations of the q regular lifts of one parity class induced by the pure affine group of the doubled room. It shows: if M is transitive on unordered pairs and the class has one visible pair, every pair in the class is lit. Whether M is transitive on pairs is open there. Compute M exactly on named small rooms.

Payoff sentence: if M is transitive on pairs in every primitive room tested, the open step for primitive rooms becomes one group statement to hand Astra (a theorem-level brief). If M has several pair orbits in most primitive rooms, that route fails as stated and the orbit list shows what a proof must distinguish.

## Prior work

- `primitive-stabilizer.md` (d99): states the reduction and the trap (the centralizer in G relabels marks but isn't a mapping-class return). No computation of M.
- d91, d92: stabilizer orbits on the 12-wall cross family and R22, all imprimitive.
- d249 (today): the unmarked orbit is the whole class in 8 of 8 rooms. That is the new leverage: the affine group is as large as the class allows.
- Search of `RESULTS.md` and `bbbb/` for "2-homogeneous", "transitive on pairs", "orbits of pairs": only the statement above.

## Method

Track the three corner permutations with the last one fixed, under the two pure braid generators, up to cell relabelling. Carry a transport permutation per class. Schreier generators at the base tuple give M on the 2-cycles of each corner permutation.

## Rooms

The eight rooms of d249, plus a 2-by-2 square as a control. No list scans.

## Control (known answer)

2-by-2 square: each of the three classes with regular lifts has q = 2, and M swaps the two (torus argument: a level-2 map moves a 4-torsion point by any 2-torsion point).

## Predictions

- M1 (50%): in every tested primitive room, M is transitive on unordered pairs in every class with q ≥ 2.
- M2 (75%): in every tested primitive room, M is transitive on the lifts of every class.
- M3 (70%): at least one of the three imprimitive rooms has a class where M isn't transitive on pairs.

## Stop result

M has more than one pair orbit in most primitive rooms. Then the pair-transitivity route is dead as stated on small rooms, and I record the orbit types.

## Budget

Under 2 CPU-minutes.

## Stage 2 (written 2026-11-28 21:23 HST, after stage 1, before any stage 2 run)

Stage 1 outcome: one pair orbit in every class of all nine rooms, but the rooms are too small to test M1. Only one class has q = 4; the rest have q ≤ 3, where transitivity on points already gives one pair orbit. Mirror pairs, interior-wall pairs and wall-wall pairs share orbits.

Stage 2 uses rooms with more regular lifts. The canonical form changes to a breadth-first relabelling from each start cell, so rooms of 9 to 25 cells are affordable. Cap: 400,000 tuples per room, 8 CPU-minutes in total.

Controls with known answers (torus argument, M acts through PSL2 of the side length):
- 3-by-3 square: every class has q = 4 and one pair orbit (PSL2(3) is 2-transitive on 4 points).
- 5-by-5 square: every class has q = 12 and three pair orbits of sizes 30, 30, 6 (the invariant is the determinant up to sign).

Test rooms (named):
- L11: 3-by-4 rectangle minus the cell (2,3).
- P10: 3-by-3 square plus the cell (3,0).
- The first room in `c3_le12.jobs.txt` at (n, W) = (9, 12), (10, 10), (12, 12).

Predictions, unchanged in content:
- M1 (50%): every primitive test room has one pair orbit in every class with q ≥ 2.
- M2 (75%): every primitive test room has one point orbit in every class.
- New, M4 (60%): if M1 fails somewhere, the failing class has pair orbits that separate by a visible geometric type (mirror, interior-wall, wall-wall).

## Stage 3 (written 2026-11-28 21:29 HST, before the tally)

Stage 2 outcome: M is the full symmetric group on the regular lifts of every class in all 10 primitive rooms (q up to 5). Controls matched exactly (3-by-3: one pair orbit; 5-by-5: orbits 30, 30, 6). R22, added after stage 2 as a known dark room: the marks' class has q = 6, M has order 72 and two pair orbits (9 and 6); the dark pair's four lift pairs sit in the 9-orbit.

Tally: what share of the 12,802 stored rooms of `c3_le12` has a primitive cell group? This sizes the payoff of a primitive-room theorem. It reads the existing list and computes block systems only. No lighting, no new rooms.

- T1: between 70% and 95% of the rooms are primitive. Point guess 85%.
- T2: the primitive share rises with area.

## Stage 4 (written 2026-11-28 21:30 HST, before the run)

Tally outcome: 12,691 of 12,802 stored rooms are primitive (99.1%). T1 failed on the high side; T2 held roughly.

Stress test at larger q, two named L-shaped rooms: L14 (3-by-5 minus the cell (2,4)) and L15 (4-by-4 minus the cell (3,3)). Cap 400,000 tuples, 5 minutes each.

- S1 (80%): both are primitive and M is the full symmetric group on every class.
