# Which change of arm length would advance the doorway proof?

The next useful target is an opening bound expressed in physical lengths. The integer-arm proof uses the number of grid squares. Refining that grid weakens the estimate, even when the physical room barely changes.

## Two checks of the proposed half-square test

Keep the arm thickness a, the vertical length 2a, and the same doorway. Take horizontal length (3+1/k)a. On the grid of spacing a/k, the L contains 4k²+k cells. I checked the single reference orbit used in the [integer-arm argument](doorway-long-arm.md).

| Horizontal length | Small squares | Period in rows | Squares reached with opposite signs | States where the two grid moves disagree |
| --- | ---: | ---: | ---: | ---: |
| 7a/2 | 18 | 36 | 18 | 0 |
| 10a/3 | 39 | 78 | 39 | 0 |

The [exact diagnostic](doorway-half-step.py) follows one orbit for each shape. It verifies the period, coverage, sign pairs, and commutation. It does not trace a source-to-target ray. For these meshes the old sufficient timing estimate g≤1/(4N) gives 1/72 and 1/156, respectively, even if the rest of the proof transfers. The old minimum tile-size condition would also apply to a/k. The numerical bounds describe that proof strategy. They do not bound actual illumination from above.

## Test a moving wall

Instead keep the original four-square dimensions except for the horizontal end wall. Move that wall by cg, with |c|≤1. Ask for one positive threshold valid for all such c, every interior lower source, and every original moving target. Start with a=4. This tests a continuum of shapes as the doorway closes. Ordinary persistence of one finite trajectory with fixed marks gives no such uniform bound.

There is a specific correction to try. In the reference cycle for the three-square horizontal arm, the ray visits the horizontal end wall once in eight rows. Moving that wall by ε changes the unfolded horizontal distance for an out-and-back visit by 2ε if the wall sequence survives. Over eight rows of vertical travel 8a, the corresponding change in horizontal speed is ε/(4a). Account for that displacement before testing clearance at the reflex corner and at the doorway. Whether the corrected trajectories keep enough clearance for every source remains open.

If this test succeeds, seek a common opening threshold over a fixed interval of arm lengths, for example [3a,7a/2]. Then express the result using the crossing position and direction at the actual cut. The [cut reduction](dent-cut-transfer.md) identifies 1,932 open 20-wall boundary patterns in its two-direction group that need at most one cut. A theorem for arbitrary pieces and marked points would need to match crossing data on both sides. These two L shapes test only the lower contribution for a specific upper target interval.
