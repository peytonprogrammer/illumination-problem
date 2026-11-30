SOUND

# Review of snapshot-orthoconvex-8052-signs.md (sha1 8e2298354c4487f0481b847c97a80cae21be5608)

Reviewer verified the snapshot hash before reading. Evidence: `review_8052.py` (exact integer sweep, own implementation) and its output `review_8052.log`. Total CPU time is under 1 second.

The claim holds. For every m >= 2 the stated room is a strictly simple 10-wall mask-8052 room, and the pair (S, T) has no vertical and no horizontal one-pass chord. So every connecting path, if one exists, reverses both velocity components. The replay finds 0 hits over the full slope period on both axes for m = 2, 3, 4. Illumination of the pair stays open, as the note says.

## Findings

1. **Room, mask, word, and rank pair: correct.** The room is the polygon (0,31H), (0,15H), (16,15H), (16,0), (32,0), (32,15H+1), (32e,15H+1), (32e,16H), (2,16H), (2,31H) with H = 4m and e = H-1. For m = 2, 3, 4 and the gate-note control, `review_8052.py` reports: 10 walls, strictly simple (no two non-adjacent edges meet, edges alternate H/V), turn word LLRLLRLLRL (a rotation of LLLRLLRLLR), cell mask 8052 with bit i+4j (same encoding as d169 `checks.py`; mask 4991 prints as `#.../##../###./####` there, so j = 0 is the bottom row). Ranks are S (1,7) and T (5,1) in every case. d169 `checks.log` line 106 lists ((1,7),(5,1)) among the 3 uncovered pairs of mask 8052. Interior: 0 < 1 < 2, 16H < 23H < 31H, 16 < 17 < 32, 0 < 15H-m < 15H. Hand check: the reflex corners are (2,16H), (32,15H+1), (16,15H), and the word has 3 R letters. The centering ratio d x4/(e x3) = 32e/(32e) = 1, so Q = 1, the first open case named in the gate note. Inequality (1) of the gate note fails (30+16e < 32e for e >= 2) and (2) fails (A = 1 < 15 <= (1+2q/H)L), as a Q = 1 escape must.

2. **One-pass definition: matches.** In `onepass.py` and in mask761-proof.md, a vertical one-pass chord is monotone in y. Inside each row strip it reflects off the strip's two vertical sides. At a gate a fold landing on a shared straight wall is a smooth contact and is allowed, and a landing on the gate's reflex endpoint is killed (the `sing` sets). `onepass.py` never checks that the fold lies inside the next strip, because the mask-761 rows only widen in the sweep direction. Mask 8052 narrows at y2 and y1 (and at x2 horizontally), so a crossing outside the next strip hits a horizontal wall and is not one-pass. `review_8052.py` uses the general rule: crossing must lie in the closed intersection of the two strips, and an endpoint is allowed only when both strips share it. On the d259 named rooms R1 and R4 its full lists equal `onepass.lists` exactly (log: vertical 186 = 186 and 27 = 27, horizontal 65 = 65 and 40 = 40). The note's windows are the exact allowed sets: y3 physical [0,2) (0 straight, 2 reflex), y2 [0,32) (32 reflex at (32,15H+1)), y1 (16,32] (16 reflex, 32 straight because x = 32 runs from y0 to y2), x2 heights (0,H] (0 reflex at (16,15H), H on the straight roof y = 16H), x1 heights [0,H) (0 on the straight floor y = 15H, H reflex at (2,16H)). The note rules out exactly the one-pass chords and makes no claim about reversing paths. Mask761-proof.md uses strict sub-windows only to certify hits; the 8052 note uses the full windows as necessary conditions, which is the correct direction for an obstruction.

3. **Symbolic proof for all m >= 2: every step checks.**
   - Vertical. The developed line is straight from E (row-2 frame, period 64e) through M to F (row-3 frame, period 64), with e(F-M) = M-E, so HM = E+eF. The row-3 group (walls 32Z) is a subgroup of the row-4 group (walls 16Z), so F continues into row 4 with images of T at (2k+1)32 +/- 15 mod 32 (17-32 = -15, 15-32 = -17). If |2(j+k)+1| >= 3 then |HM| > 96e-2-16e = 80e-2 > 32e+32 = 32H, since 48e > 34. The window set is symmetric under x -> -x, so k = -j. Then HM = 32e+u+ev and |M| < 32 give v < (32-u)/e. The slope is (32-u+v)/H - 64j, and m/H = 1/4 gives v + m lambda = (5/4)v + (32-u)/4 - 64mj. The bounds -16 < v, |u| < 2 give a value strictly between -25/2 and 34(5/(4e)+1/4) = 17/2+85/(2e) <= 102/7 (about 14.57) for e >= 7. Neither +/-15 mod 32 lies in that open interval. The source is relaxed to the whole window |u| < 2, so the bound is necessary for every launch.
   - Horizontal. Column extents from y1 are [-15H,H], [0,H], [0,16H]; T is at height -m = -H/4 and S at 8H; both terminal travels are 1. The E frame agrees with the right column across the shared roof H, so V is in -H/4 + 32HZ or 9H/4 + 32HZ. The F frame agrees with the left column across the shared floor 0, so Z is in +/-8H + 32HZ. E and F frames differ by a translation 2Hi in the middle group. E = V+lambda and F = Z-lambda give E+F = V+Z independent of lambda, i, and signs. The four residues -33/4, -23/4, 31/4, 41/4 mod 32 avoid (-1,3), which is the range of (E+F)/H. Note: this step uses neither the middle width 14 nor the winding i.
   - The prose "strictly between -25/2 and 17/2+85/(2e)" and "102/7 < 15" are exact. No step depends on a scan.

4. **"Must reverse both velocities": correct.** Walls are axis-parallel, so a reflection flips one velocity sign and keeps both magnitudes. S and T differ in both coordinates, so neither component is zero. A path whose vertical velocity never flips never touches a horizontal wall (and never a convex corner, which would reverse both). It reflects only off vertical sides, so it is monotone in y. The room is orthoconvex, so every horizontal cross-section between gate levels is one interval, and the path visits the four row strips in order. That is a vertical one-pass chord in the sense of finding 2. The same holds for x. So missing both lists is equivalent to every path reversing both components. The only unstated convention is that a convex-corner hit does not continue as a one-pass ray; any convention for convex corners gives the same conclusion here, since the allowed gate windows contain no convex corner.

5. **Exact replay, full period: 0 hits for m = 2, 3, 4.** Slopes are n/D with integer n (the end position is +/-(x+n) plus an integer, so a lattice chord has integer n). The outcome is periodic in n with period P = 2D lcm(strip widths), checked against n +/- P in the script. Results (`review_8052.log`):

   | m | axis | D | period | hits | reached last strip | closest end to target |
   |---|---|---|---|---|---|---|
   | 2 | vertical | 66 | 29568 | 0 | 2373 | 18 vs 17 |
   | 2 | horizontal | 16 | 4096 | 0 | 254 | 145 vs 184 |
   | 3 | vertical | 99 | 69696 | 0 | 3432 | 20 vs 17 |
   | 3 | horizontal | 16 | 6144 | 0 | 380 | 218 vs 276 |
   | 4 | vertical | 132 | 126720 | 0 | 4500 | 20 vs 17 |
   | 4 | horizontal | 16 | 8192 | 0 | 510 | 291 vs 368 |

   The m = 2 room is the note's example: grid (0,2,16,32,224) and (0,120,121,128,248), S = (1,184), T = (17,118). The positive control is the gate note's exact control room (0,2,4,10,15)/(0,2,3,6,8), S = (1,7), T = (7,1), also mask 8052 with ranks (1,7)/(5,1). It gives 22 vertical hits per period 360, including n = 60 (lambda = 10), with gate abscissas 1, 1, 9 and end 7 as the gate note states. It also gives 12 horizontal hits per period 144. So the sweep detects hits when they exist. The vertical m-family closest misses (18 or 20 against 17) agree with the symbolic residue gap.

## Minor notes (no effect on the verdict)

- The note could state the convex-corner convention once, and say that `onepass.py` cannot be applied unchanged to 8052, because 8052 narrows in the sweep direction.
- The horizontal obstruction is stronger than written: it holds for any middle width and any i, because E+F = V+Z.
- The opening "Prediction" paragraph about launch-sign symmetry is framing and is not used by the proof.
