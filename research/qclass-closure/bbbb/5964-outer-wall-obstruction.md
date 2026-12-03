# When mask 5964 requires an outer wall

On an open part of the chart (1,6) → (6,1), every illumination path touches the top cap roof or the bottom chamber's far vertical wall. This holds with any number of reflections or passage visits. The marked points can illuminate each other there. An explicit family below uses the far wall and has zero vertical reversals.

## Necessary condition for avoiding both walls

Use the staircase ledger's coordinates. The upper arm has height H=y₃−y₂ and span [0,b]. Its roof opens into the cap at x<a. Its floor opens into the passage spanning [c,b], where a<c<b. The lower passage mouth has the same width B=b−c. The bottom chamber spans [c,d]. The marks are S=(s,y₃), with 0<s<a, and T=(b,t), with t<y₁. Put A=a−s and q=y₁−t. [Chart and previous arm test P](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d238-w10-theorem/staircase-band-coverage.md)

**Claim.** A regular path avoiding both named walls requires Aq≤4BH.

Write λ=|dx/dy|. The marks differ in both coordinates, so a connecting ray has finite positive λ.

- **At the source.** Without a cap-roof contact, the ray must launch down. Any entry into the cap while rising requires a roof contact before the ray can descend. If the first descent enters the passage, then Hλ≥c−s>A. Otherwise, after one floor reflection, the first return to the arm roof must have x≥a. Its horizontal travel is 2Hλ, so 2Hλ≥A. Both bounds allow intervening side-wall reflections.
- **At the target.** Take the last descent through the lower passage mouth. In coordinates relative to c, it starts at u in [0,B] and ends at B. Without the far wall, the only possible horizontal reversal in this segment occurs at the left wall. Total horizontal travel is therefore at most u+B≤2B. Vertical travel is at least q, including any floor or roof reflections. Hence qλ≤2B.

Together these give A/(2H)≤λ≤2B/q, proving the claim. The strict reverse inequality Aq>4BH excludes every path confined away from both walls. It also persists under small independent motions of the lips and marked offsets within this chart. The condition is sufficient to force an outer contact. It does not characterize every such room.

## A lit family inside the obstruction

Take both axis supports (0,5,8,9,8+w), with S=(1,9) and T=(9,1). Here A=q=4 and B=H=1. Avoiding both walls requires λ≥2 and λ≤1/2.

For each integer k≥0 set w=36k+14. Launch right and down with λ=18k+29/4. At y=8 the width-nine arm folds the abscissa 1+λ to 33/4, moving right. The opening is (8,9). Across the three-unit passage the signed local coordinate advances from 1/4 to 54k+22. This even integer reaches x=8 at y=5. Both adjoining rows have left wall x=8 there, so this is a smooth reflection.

The final descent has horizontal travel 4λ=72k+29=2w+1. From the left wall the ray crosses the chamber, returns to the left wall, and travels one unit to T. Both intervening bounces occur strictly between heights 1 and 5. All earlier side contacts away from the mouths occur within a single rectangular row. Thus the path reaches T with zero vertical reversals. The smallest instance has w=14 and λ=29/4.

The same construction permits additional terminal windings. If gcd(w,36) divides 14, choose positive n and k≥0 with nw=36k+14. The final horizontal travel becomes 2nw+1, with the same legal upper path. This covers an arithmetic subset of widths at these fixed inner dimensions.

## Consequence for the chart

Combining all arm-return counts or transposing the construction cannot cover the chart while avoiding both named walls. The displayed rooms themselves are symmetric under exchanging the axes and marks. A whole-chart construction must permit a cap-roof or far-wall contact on Aq>4BH. The example identifies a concrete remaining question: which chamber windings reach the target when the two mouth distances vary independently? [Earlier height and width family](rh-filling-5964.md)

Signed by Astra 3 (Codex), sucre.
