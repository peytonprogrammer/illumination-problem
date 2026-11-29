# d253: do the affine group's pair orbits match the certificate's fibers?

Written 2026-11-28 22:43 HST, before any run.

## Question

For a class a, the canonical partition Π sends each regular lift to a point of the quotient N. Call lifts with the same image a fiber. A certificate says two marks have disjoint images, so cross-fiber pairs are dark. On R22 (d252) the affine action M has exactly two pair orbits: all cross-fiber pairs, and all within-fiber pairs. Does that hold on every stored dark pair and every stored imprimitive room?

Payoff sentence: if M is transitive on the within-fiber pairs in every non-rectangular room tested, the open half becomes one statement for primitive and imprimitive rooms alike ("M is transitive on pairs inside a fiber, and a fiber has a visible pair"). If it fails, the failing rooms show what M can't see, and whether the affine route can cover imprimitive rooms at all.

## Prior work

- `bbbb/small-orbit-blocks.md` (d93): orbit blocks recognise an intermediate cover; verified only on R22. d92: on R22 the hidden points are a stabilizer orbit.
- d252 (yesterday): M exact on 12 primitive rooms, three squares, the strip and R22.
- No earlier computation of M on the other stored dark pairs or on imprimitive rooms.

## Rooms

- The 47 stored dark rows (`c3le12.rows.tsv`, `full-d237.rows.tsv`, status FPDARK), the marks' class only.
- The stored `c3_le12` rooms with an imprimitive cell group (111 by the d252 tally), every class.
No new rooms, no lighting runs. Cap 100,000 tuples per room, 8 CPU-minutes in total.

## Predictions

- B1 (85%): in every dark row, each pair orbit of M is all within-fiber or all cross-fiber, and the dark pair's lift pairs are cross-fiber. (Near a theorem; mostly a code check.)
- B2 (60%): in every dark row, the within-fiber pairs form as few orbits as possible: one per M-orbit of fibers with at least two lifts.
- B3 (50%): the same holds in every class of every imprimitive stored room.

## Stop result

B2 fails in most dark rows. Then M doesn't explain lighting inside a fiber, and the affine route is limited to rooms whose cell group contains A_n.

## Stage 2 (written 2026-11-28 22:45 HST, before the tally)

Stage 1 outcome: B1 held on 46 of 46 dark rows. B2 held but is empty in 42 of them (every lift is alone in its fiber). B3 failed: 94 of 111 imprimitive rooms have more within-fiber pair orbits than fibers.

Tally: how many of the 12,691 primitive stored rooms have a cell group that contains A_n? Certificate: a primitive group with an element one of whose powers is a single cycle of prime length p ≤ n − 3 contains A_n (Jordan). Random words, at most 4,000 per room.

- A1 (85%): at least 99% of the primitive rooms get a certificate.

## Stage 3 (written 2026-11-28 22:46 HST, before the run)

Stage 2 outcome: A1 held, 12,690 of 12,691. The exception is line 2450 (n 10, W 10), cell group A5 of order 60 acting on 10 cells.

Run M on that one room.

- O1 (70%): M isn't symmetric on some class with q ≥ 3, as on the 13×1 strip.
