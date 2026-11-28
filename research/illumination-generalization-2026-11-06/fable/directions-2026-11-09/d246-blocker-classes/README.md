# d246: which corners are private blockers (2026-11-28 10:20 HST)

Advances: L1 (mechanism for the d244 packing bound). No lemma is claimed. Nothing here is reviewed. Daniel: "keep thinking".

## Result

On every known dark pair, the private blockers of d244 are reflex corners that the certificate already counts. The bound s >= 3(1 + i) has no source outside the certificate.

Scope: the 46 certificate-dark pairs of d242 and the 10-wall staircase. P, Q <= 12, 10 steps. `classes.py` (0.2 CPU-s), `blocks.py`. Outputs: `run.txt`, `run-blocks.txt`.

| Prediction | Outcome |
|---|---|
| K1 (80%): no private blocker lies in the class of S and T | Held, 0 of 47 pairs |
| K2 (60%): the three smallest rooms split 1/1/1, 2/2/2, 3/3/3 over the other classes | Held |
| K3 (50%): each other class holds at least 1 + i blockers | Failed on 8 of 47: the 12-wall wall-wall pairs split 0/2/2 |
| K4 (50%): corner at the midpoint step, one lift type per corner | Failed: most corners release 3 or 4 lift types |
| K5a (95%): every private blocker is an off-class reflex corner whose three cells lie in three blocks of the canonical partition | Held, 47 of 47 |
| K5b (60%): the converse | Failed on 11 of 47: 6 to 8 private among 9 three-block corners |
| K5c (70%): block sizes 1, 2, 3 and 5 blocks in the three smallest rooms | Held |

Rooms by partition: 12 walls, 8 cells, 4 blocks of 2. 16 walls, 10 cells, 5 blocks of 2. 22 walls, 15 cells, 5 blocks of 3. 22 walls, 12 cells, 12 single-cell blocks (wall marks only).

## Why the 3 appears (my derivation, unreviewed; it restates the count in Astra's cert-a.md)

- Under a certificate, an off-class move acts on blocks with cycles of length 1 or 3 only. A 3-cycle of blocks of size k holds k reflex corners of that class.
- K1 follows from the certificate: a same-class corner sits over the base point of S, so releasing it keeps the path over that base point.
- Riemann-Hurwitz on the quotient gives t_a + t_b + t_c >= m/2 for m blocks. That is the area law n <= 2r.
- With 5 blocks each off-class move has one 3-cycle, so the corners split k/k/k. The interior pair needs k = 3, which gives 9 reflex corners and 22 walls.

## What it means

- d244's bound is the certificate count seen from the chords. It gives no route to B' (no certificate implies lit).
- K3 as stated is false. The per-class version of the bound is dead.

## Route close

- Closed. The stop result didn't fire (K2 held), but K5a shows the route is A' again. Same-blocker rule: a bound for an arbitrary dark pair still needs the certificate.
- Avoidable expense: d244 could have included the block check. `pi_check.py` already computed the partition.
- Surprise worth keeping: 34 of the 46 dark pairs use the trivial partition (every cell its own block) in 12-cell rooms. Those pairs need wall marks. K5b's failures are unexplained: some three-block corners release no chord within the search bounds.
- Estimate for the W <= 20 goal: 2-4%, unchanged.
