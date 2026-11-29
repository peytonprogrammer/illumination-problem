# d247: two-step chords and the connectivity half (2026-11-28 14:26 HST)

Advances: L1 (the connectivity half of the split in bbbb/tr-split.md). No lemma is claimed. Nothing here is reviewed. Daniel: "keep thinking".

## Result

On the tested rooms, lighting between same-class marks is almost always one chord of two primitive steps. The census support for transitivity rests on 32 pairs.

Scope: all 12,802 rooms of c3_le12 (W <= 22, area <= 12) and every 20th line of the d237 list (31,737 embedded rooms, W = 22 to 26). Marks: interior and smooth wall points. Tracing only. Under 2 CPU-minutes in total. Scripts: `twostep.py`, `diameter.py`, `exceptions.py`.

Notation from tr-split.md: E is lighting, P is equality of block sets on the canonical partition. E2 is "joined by a chord of exactly two primitive steps". E2* is its transitive closure.

| Prediction | Outcome |
|---|---|
| N1 (65%): E2* = P with P, Q <= 12 | Failed on 45 of 38,057 classes in c3_le12. All 45 hold with P, Q <= 40. The d237 sample needed 40 on 422 of 96,153 classes |
| N2 (70%): P, Q <= 2 isn't enough | Held |
| N3 (60%): N1 fails on under 1% of rooms | Held: 44 of 12,802 |
| D1 (70%): some lit pairs have no two-step chord | Held, but only 32 of 110,724 pairs in c3_le12 and 0 of 270,196 in the d237 sample |
| D2 (60%): E2 diameter at most 3 | Held: diameter 1 in 134,174 classes, 2 in 26 |

The 32 exceptional pairs have no two-step chord at P, Q <= 150. Each is lit by a four-step chord. They sit in 12-, 16- and 20-wall rooms.

## What the test could and couldn't show (my derivation, unreviewed)

- A chord of 2j steps passes j - 1 regular same-class points, so it is a chain of two-step chords. Hence E is inside E2*, and E2* is inside P.
- So E = P on the census already implies E2* = P. The N1 run confirmed something d242 had settled. Only the direction bound is new there.
- A primitive step never meets a corner in its interior. So a two-step chord fails only when its midpoint or endpoint is a corner. Connectivity (E2* = P) involves no blocking: it is a statement about midpoints.
- In a class with two marks, lighting is the same as one two-step chord. There the whole open step is the midpoint statement.
- Maps of the unfolded room that fix every lattice point can't rescue a blocked triangle S, A, T. They fix the corner inside it too. I checked this for twists along either chord.

## Prior work I missed (added after the run)

d239 (my own note) saw "all same-class pairs at k = 2" on the pyramid (area 73) and the gap room (area 285), and withdrew it as leverage because of cert-b-short-steps.md. This run repeats that observation at census scale. RESULTS.md had no entry for d239 to d246, so the concept search missed it. The entries are added now.

## What it means

- The census is weak evidence for transitivity. Only 32 pairs need a relay, and each relay is one extra two-step chord on the same line.
- In large rooms two-step chords can't cover lighting: cert-b-short-steps.md gives lit pairs with no short chord. So the small-room picture doesn't transfer.
- The split is sharper: connectivity is the midpoint statement, and transitivity is where blocking enters. Neither has new leverage. Connectivity is the single-state step of d61, d219 and d220.

## Route close

- Closed. No brief to Astra: the question it would ask is the single-state step she already named.
- Avoidable expense: the N1 run. The inclusion of E in E2* takes two lines and makes N1 a consequence of d242.
- Surprise worth keeping: on small rooms lighting equals a single two-step chord in 99.97% of pairs. A census can't test transitivity unless it targets pairs with no two-step chord.
- Estimate for the W <= 20 goal: 2-4%, unchanged.
