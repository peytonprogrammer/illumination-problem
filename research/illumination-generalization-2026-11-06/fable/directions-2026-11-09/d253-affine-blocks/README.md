# d253: affine pair orbits versus certificate fibers (closed 2026-11-28 22:50 HST)

Status: COMPUTED on stored lists, not reviewed. Lemma: L1 (the open half B′, "no certificate implies lit").

## Question

Do the pair orbits of the affine lift action M (d252) match the fibers of the canonical partition Π? See `PREDICTION.md`, written before each run.

## Outcomes

| Prediction | Result |
| --- | --- |
| B1 (85%): each pair orbit is all within-fiber or all cross-fiber; the dark pair is cross-fiber | Held, 46 of 46 dark rows |
| B2 (60%): one within-fiber pair orbit per fiber orbit, dark rows | Held, 46 of 46, but only the four R22 rows test it |
| B3 (50%): the same in every imprimitive stored room | Failed: holds in 17 of 111 |
| A1 (85%): at least 99% of primitive stored rooms have a cell group containing A_n | Held: 12,690 of 12,691 |
| O1 (70%): M isn't symmetric on the one exception | Held: M has order 4, lift orbits [2, 2] |

## What the runs show

1. **The 42 wall-mark dark rows are one kind of room.** Π is discrete, each of the 4 lifts is alone in its fiber, and M = S_4. All six lift pairs are dark. So a symmetric M says "all pairs lit or all pairs dark", and the visible seed decides which.
2. **Imprimitive rooms: M sees more than Π.** In 94 of 111 rooms a class has one Π block and several pair orbits (for example [4, 2], [6, 4], [12, 3], [8, 4, 2, 1]). In some, M isn't transitive on lifts.
3. **Symmetry doesn't explain it.** Split by deck group order and B3: (1, fail) 13, (1, hold) 1, (2, fail) 79, (2, hold) 16, (4, fail) 2. Thirteen rooms with no symmetry fail.
4. **Stored rooms split three ways.** Cell group contains A_n: 12,690. Imprimitive: 111. Primitive without A_n: 1 (line 2450 of `c3_le12.jobs.txt`, n = 10, W = 10, cell group A5 of order 60). On that room M has order 4.

## Conclusion

The stop result for the imprimitive extension is met. The affine route explains lighting only where the cell group contains A_n. That covers 99.1% of the stored rooms, but the statement "contains A_n implies M symmetric" has 12 rooms of evidence and no proof route (d252, Astra: blocked at d99's marked return). The goal also needs the other 0.9%.

## Route close

- Avoidable expense: the dark run recomputed one room 42 times (177 CPU-s). Cache M by room.
- Surprise: 13 imprimitive rooms with no symmetry have several pair orbits inside one Π block. Π isn't the finest affine-invariant structure on lifts.
- Surprise: one stored room has cell group A5 on 10 cells. It's the only primitive room without A_n in 12,691.

## Files

`blocks.py` (`dark`, `imprim`), `antally.py`, `oddroom.py`, `run-dark.txt`, `run-imprim.txt`, `run-antally.txt`, `run-oddroom.txt`, `run-oddroom-M.txt`.
