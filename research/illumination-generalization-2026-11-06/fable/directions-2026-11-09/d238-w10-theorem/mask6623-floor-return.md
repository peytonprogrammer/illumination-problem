Advances: T10, mask 6623. A single floor reflection joins all seven residual placements for the named column widths and middle heights.

**Prediction before replay.** From the smooth floor point (3,0), take the two upward rays with velocities (−2,1) and (2,1). Each enters its own terminal strip below the lip. Its next visit to the mouth wall lies above the lip. I predict that at every positive integer height below its roof it passes through the unique integer abscissa inside its terminal strip.

**Comparison with 8052.** Both examples force a return through a thin passage. In 6623 the floor continues across both mouths, the terminal widths agree, and their centers lie on the marked grid. These facts let one direction prescribe both terminal phases at every integer height. After vertical normalization the two low roof levels collapse together. D270 treats two perpendicular pinching passages; the two low columns here lie in series along the same axis. D271 requires the limiting room to remain in its stratum, whereas the connecting band here disappears. Neither result supplies this certificate. [D270](../d270-review-two-passage/review.md) · [D271, check 5](../d271-review-mark-boundary/review.md)

## Floor reflection certificate

Use consecutive x-levels 0, 2, 3, 4, 6 and column heights P, 1, 2, Q above a common floor. Assume P and Q are integers with P > Q > 2. Let S=(1,a) and T=(5,b) with integer heights 0 < a < P and 0 < b < Q.

The left and right rays from (3,0) enter their respective terminal strips at (2,1/2) and (4,1/2). Between the floor and these crossings their heights stay below both low roofs. In either terminal, a round trip to the outer wall and back spans four horizontal units and raises the ray by two. Every subsequent encounter with the mouth wall therefore has height 1/2 + 2j, j ≥ 1. Already the first return, at 5/2, clears both lips. All later encounters lie on solid wall until the ray reaches its prescribed mark. Truncating below the terminal roof avoids its corners.

At height one the rays are at (1,1) and (5,1). Each further unit of rise advances the ray two horizontal units within a width-two strip, taking its center back to its center. Thus the two rays reach S and T at heights a and b. Reversing the left ray gives incident velocity (2,−1) at (3,0). The smooth floor reflects it to (2,1), precisely the right ray. This joins the marks by one legal billiard path.

For the original pair take P=16m, Q=8m, a=8m and b=4m. The forward launch from S is (−2,−1), and T is reached after 12m primitive steps. More generally the launch is (−2,−1) for even a and (2,−1) for odd a. The total is a+b steps.

## Coverage and exact replays

D169 leaves only the pairs (1,j) to (7,5), for doubled ranks j=1,…,7. Here those two open terminal columns have precisely the integer abscissas 1 and 5. The proof includes marks on supporting lines and all integer heights in those columns. D169 covers the other placements. Hence **every distinct interior lattice pair is lit in every room of this two-parameter subfamily**. [D169 exact placement ledger, §3](../d169-review-d15r3/checks.log)

The independent d212 tracer replayed three prescribed chords. Each reached its specified target and touched the floor exactly once at (3,0). The third case checks independent roof heights and an odd source height. [Integer cell tracer](../d212-review-descent-skeleton/checks.py)

| P, Q | a, b | Primitive steps |
|---|---|---:|
| 16, 8 | 8, 4 | 12 |
| 272, 136 | 136, 68 | 204 |
| 11, 7 | 3, 6 | 9 |

To replay a row, build the four rectangles from the statement with the tracer's `rects` function. Call `trace(room, (1,a), (2 if a%2 else -2,-1), a+b, levels=True)`. The floor event must occur at step a.

**First open step.** For general widths, one unit of rise need not return either ray to the marked abscissa. The two terminal phases must then match while both first entries stay below their lips. The finite residual list for the full word still has masks 1631, 3679, 6623, 6591 and 5055. This result removes the stated metric subfamily from all seven entries of 6623. It gives no full-mask or full-word closure. [Placement list and blockers](stacked-hall-certificate.md#finite-residual-list-at-the-stop)
