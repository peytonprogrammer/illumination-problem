# Review: mask 8051 transfer of the mask-761 proof

Target: `mask8051-transfer.md` and the "Mask 8051" section of `transfer-6131.md`.
Context read: `../d238-w10-theorem/mask761-proof.md`, `review.md`, `onepass_masks.py`, `../d238-w10-theorem/onepass.py`, `../d169-review-d15r3/checks.log` and `checks.py` (rank convention), and `qclass-closure/bbbb/t10-pyramid-2.md`.

**Verdict: SOUND.** The reflection y' = Y3 - y maps every residual 8051 placement to a room that agrees with the auxiliary 761 room wherever the 761 witnesses travel. Every chord the 761 proof constructs stays legal. The four necessary inequalities and the eight-witness certificate use only x, w-x, u-w, z-u, a, d, b, h-b, which are positive for all three source ranks. The gaps below are editorial. None changes the conclusion. With the 761 proof (reviewed SOUND WITH GAPS, gaps since closed in its text) and d169 Theorem 3, mask 8051 is closed for all distinct real interior points.

Checks: `review_8051_checks.py`, output in `review_8051_checks.log`. Result: 26 PASS, 0 FAIL, under 1 CPU-second. Five named rooms, exact integers and `Fraction`, no parameter sweep.

## 1. Reflected room and the vertical sweep

- **Frame.** `ROWS[8051] = (2,3,4,1)`, so the native row widths bottom to top are X2, X3, X4, X1, which the note names w, u, V, c. Under y' = Y3 - y the rows become, bottom to top, [0,c]x[-q,0], [0,V]x[0,h], [0,u]x[h,U], [0,w]x[U,U+f], with q = gy3, h = gy2, d = gy1, f = gy0. The auxiliary 761 room differs only in the bottom row, [0,w]x[-q,0].
- **Coincidence.** The vertical sweep from S = (x, U+a) to T = (z, h-b) visits only h-b <= y' <= U+a. Both rooms are identical on y' > 0. The corners at the gate levels are (u,h), (V,h), (u,U), (w,U), the same in both rooms. The left wall x = 0 is straight from -q to U+f in both rooms. The corner that differs, (c,0) versus (w,0), lies on y' = 0, which the sweep never reaches because b < h.
- **Legality.** The 761 vertical argument (fold agreement on (-w,w) and (-u,u), smooth contact at 0, strict avoidance of the reflex endpoints) therefore applies word for word. x = c plays no role in the top row, which has width w.
- **Exact confirmation.** In rooms A, B, and C the complete vertical lists of `onepass.py` (761 aux) and `onepass_masks.py` (8051) agree exactly: period 7200 with 372 hits, and period 1008 with 54 hits twice. All vertical window witnesses hit in both rooms.

## 2. Horizontal sweep after x' = w

- **Cross sections.** Reflected 8051 columns, right to left: (u,V) has [0,h], (w,u) has [0,U], (c,w) has [0,U+f], and (0,c) has [-q,U+f]. The 761 aux room has [0,h], [0,U], and [-q,U+f] on (0,w). The first two strips and their gate at x' = u coincide.
- **Gate at x' = w.** The 761 proof uses the window 0 < F' < U and, after subtracting the period 2Ui, aims at the actual target U+a. So the physical ray crosses x' = w at F' in (0,U) and the last leg is the straight segment from (w,F') to (x,U+a). Its ordinates lie strictly between min(F', U+a) > 0 and U+a < U+f. In 8051, (w,U) is still reflex and (w,0) becomes a smooth floor point. The crossing is strictly inside (0,U), so both facts are harmless.
- **Three ranks.** For x < c, the leg enters (0,c) at a height in (0,U+a), so it passes strictly above the reflex corner (c,0) and below the top wall. For x = c, the leg lies in the open strip (c,w) except for its endpoint S, which is an interior point of the native bottom row. For c < x < w, the leg ends before x' = c. In all three cases the leg lies in the open band (0,U+f), which is inside the 8051 room on 0 < x' < w. The note's claims are correct.
- **Exact confirmation.** All horizontal window witnesses replay as hits in both rooms, with the native 8051 numerator equal to minus the 761 numerator. In room A (x < c) the sample witness crosses x' = c at 71/7, and in room D at 1433/89, both strictly inside (0, U+f). Over a common period, every 761 horizontal hit whose physical crossing at x' = w is in (0,U) and whose last leg is straight also hits in 8051 (2 of 2 in A, 4 of 4 in B and C).
- **Not every 761 hit transfers.** In room A, 685 of 910 horizontal 761 hits over period 15680 miss in 8051, and 699 8051 hits miss in 761. Each 761-only hit bends in the last strip, where 8051 has a different floor. The proof uses only constructed window witnesses, so this is expected. See gap 2.

## 3. Residual ranks and frame map

- `checks.log` line 85 lists exactly three uncovered pairs for `4x4 mask 8051 #.../####/###./##..`: ((1,1),(7,5)), ((2,1),(7,5)), ((3,1),(7,5)). In `checks.py`, `val()` uses odd ranks for open intervals and even ranks for grid lines.
- Rank (r,1) puts S in native row 0, Y0 < y < Y1, of width X2 = w. x-ranks 1, 2, 3 give 0 < x < c, x = c, and c < x < w. Rank 4 would be the wall x = w, so these three are all. After reflection, S = (x, U+a) with a = f - (sy - Y0) in (0,f).
- Rank (7,5) puts T in (X3,X4) x (Y2,Y3), the row of width V. After reflection, T = (z, h-b) with u < z < V and b = ty - Y2 in (0,h).
- These are exactly the 761 residual placement ((1,7),(5,3)) in `mask761-proof.md`, with x allowed anywhere in (0,w). The bitmask decoding (nibbles 0011, 0111, 1111, 0001 from the low end) matches `ROWS`.

## 4. Necessary inequalities and certificate

Inequalities 1 and 2 are proved by constructing vertical window chords, and inequalities 3 and 4 by horizontal window chords. Sections 1 and 2 show each such chord is legal in 8051. The eight certificate witnesses are vertical. The SMT relaxation uses only the positive quantities X = (x, w-x, u-w, z-u) and Y = (a, d, b, h-b). Neither c nor q appears. So the certificate applies unchanged. Rooms D and E have no vertical window witnesses, fail only inequality 3, and still hit horizontally in 8051, at x < c and x = c.

## Gaps

1. **Low. Axis wording (mask8051-transfer.md, Residual placements).** "Native horizontal grid lines 0<c<w<u<V" names x-coordinates, which are vertical grid lines. Write "the native x-coordinates of the vertical grid lines".
2. **Low. Scope of "the same witness" (mask8051-transfer.md, Transfer, and transfer-6131.md, Mask 8051).** The argument applies only to chords the 761 proof constructs: vertical windows and horizontal windows with 0 < F' < U. Arbitrary 761 hits don't transfer, as room A shows (685 of 910 horizontal hits miss). The note says this implicitly ("the constructed chords themselves"). One explicit sentence would prevent misuse.
3. **Low. Inequality proofs (mask8051-transfer.md, last paragraph).** The note should say why the four inequalities stay necessary: each is proved by exhibiting a window chord, vertical for 1 and 2 and horizontal for 3 and 4, so the "fails implies a hit" direction transfers through sections 1 and 2.
4. **Low. Provenance (transfer-6131.md, Mask 8051).** "An independent Codex subagent ... returned SOUND" cites no artifact. Link the review or drop the sentence. This file is the first recorded review.
5. **Observation.** In 8051 the corner (w,0) is smooth, not reflex, so the 8051 room admits more horizontal chords than the 761 window counts. The proof doesn't need them.

## Commands run

```
python3 -B onepass_masks.py --self-test
/tmp/illum-smt/bin/python -B review_8051_checks.py > review_8051_checks.log 2>&1
```

Rooms (8051 native gx; gy; S; T), each with its 761 aux tuple (w,u,V;q,h,d,f;x,z,a,b):

- A: (3,5,2,8); (4,2,8,2); (2,2); (16,12). Aux (8,10,18;2,8,2,4;2,16,2,6), x < c, all four inequalities hold.
- B: (1,3,8,6); (6,2,10,2); (2,2); (16,16). Aux (4,12,18;2,10,2,6;2,16,4,8), x > c, inequality 4 fails.
- C: (2,2,8,6); same gy, S, T as B. Same aux, x = c.
- D: (10,14,6,1770); (6,5,16,2); (1,2); (90,26). Aux is the t10-pyramid-2 candidate (24,30,1800;2,16,5,6;1,90,4,15), x < c, 0 vertical hits.
- E: (2,46,12,3540); (12,10,32,4); (2,4); (180,52). Aux is that candidate doubled, x = c.

The script imports `onepass.py` and `onepass_masks.py` without modifying them. Total CPU time was under 1 second.
