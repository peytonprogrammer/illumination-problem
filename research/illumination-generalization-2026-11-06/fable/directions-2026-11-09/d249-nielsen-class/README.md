# d249: is the direction orbit of a room its whole Nielsen class?

Closed 2026-11-28 16:16 HST. Computed on eight named rooms, not reviewed. No proof step follows. Estimate for the W ≤ 20 goal: 2–4%, unchanged.

## Question

The doubled room covers the pillowcase with degree n (the number of cells). The four corner half-turns give a tuple (g_a, g_b, g_c, g_d) with product 1. Changing the direction by a level-2 lattice map acts on the tuple by a pure braid. Is the orbit of the room's tuple every tuple with the same group and the same four classes?

Payoff sentence: if the orbit is the whole class, "this room has a dark pair" depends only on the group and the four classes, so one convenient surface per class decides it.

## Result

| Room | n | Group order | Primitive | Class, last entry fixed | In the orbit |
|---|---|---|---|---|---|
| staircase | 5 | 60 (A5) | yes | 72 | 72 |
| n6W8a | 6 | 24 | no | 24 by cycle type, 12 by conjugacy | 12 |
| n6W8b | 6 | 24 | no | 24 by cycle type, 12 by conjugacy | 12 |
| n7W8a | 7 | 5,040 (S7) | yes | 384 | 384 |
| n8W10 | 8 | 20,160 (A8) | yes | 864 | 864 |
| n8W12 | 8 | 40,320 (S8) | yes | 51,840 | 51,840 |
| n8W14 | 8 | 20,160 (A8) | yes | 12,852 | 12,852 |
| n8W16 | 8 | 96 | no | 36 | 36 |

The orbit is the whole class in 8 of 8 rooms, when you define the class by conjugacy classes in the room's group. Raw output: `run.txt`, `run-gap.txt`, `run-tworooms.txt`.

The two 6-cell rooms looked like exceptions (12 of 24). Three of their corner classes have cycle type (1,1,2,2), but the group has two conjugacy classes of that type, of sizes 3 and 6. Counting by cycle type lumps three class assignments together (216 = 3 × 72 tuples with all entries free). With the assignment fixed, the class has 72 tuples and the orbit has 72. The other tuples are the same room with its parity classes permuted: room b, relabelled, lands in room a's orbit under one class order and in the other half under another.

## Predictions

- H1 (55%), orbit equals the class in every tested primitive room: held, 5 of 5. As written for all rooms with the class by cycle type, it fails on the two 6-cell rooms. With the class by conjugacy, 8 of 8.
- H2 (80%), orbit is at least half of the class: held.
- H3 (70%), the cell group is the full symmetric group: failed. S_n in 2 of 8, A_n in 3, a small imprimitive group in 3.

## Prior work

- Searched `RESULTS.md` and `bbbb/` for "Hurwitz space", "Nielsen class", "lifting invariant", "constellation", "planar map", "dessin" before the run: no hit on the orbit question.
- Missed until the write-up: the group itself is charted. `primitive-stabilizer.md` and `bbbb-split.md` (d99) split rooms into primitive and imprimitive and show the sheet group contains A_n for primitive rooms with n ≥ 49. d176 lists "natural action incl. A_n" as a remaining L1 case. H3 repeated a question those notes answer in outline.
- A marked version (track the pair S, T through the braid action) is the action of the affine stabilizer on pairs. That is route B, closed at d91 (`RESULTS.md`, "route B is dead").

## What this means

- On these rooms, "has a dark pair" depends only on the group and the four conjugacy classes. Lighting is invariant along the orbit, because level-2 maps send lattice points to lattice points of the same class.
- It gives no proof step. A general one-orbit theorem for four branch points is not something I can cite (guess from memory: known results cover pure-cycle classes and many branch points, not this case). Even with it, you still need one fully lit surface per class, which is the same lighting problem.
- Following the pair S, T through the orbit reaches the blocker that stopped route B. I have no new leverage there, so I stop.

## Route close

- Decision: closed. No brief to Astra, no review requested (evidence only).
- Avoidable expense: the first run analysed one room because the room filter matched nothing in the list. The class by cycle type was the wrong definition and cost two extra checks. A concept search for "primitive" before writing H3 would have removed that prediction.
- Surprise: one orbit per class in 8 of 8, including imprimitive rooms. Worth pursuing only if a use for a class-level invariant appears.
- Scope: the gap and two-room checks ran after the predicted run, on the two named 6-cell rooms, under 5 CPU-seconds. Total under 1 CPU-minute.
