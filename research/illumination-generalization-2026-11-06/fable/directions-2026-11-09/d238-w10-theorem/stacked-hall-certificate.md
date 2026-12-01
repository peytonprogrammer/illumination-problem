Advances: T10, stacked hall LLLLLLRLRR. The word remains open.

## Decision

Stop at the thin-passage boundary. Mask 6623 admits integral placements where neither axis has a one-pass witness, even with arbitrary side winding. The proof uses the two terminal signed rows and allows contacts at both gate endpoints. This rules out applying the d262 one-pass generator to the whole word. A subsequent [floor-return certificate](mask6623-floor-return.md) lights this family for every m and all its interior lattice pairs. General mask dimensions remain open.

## Priority from the existing ledgers

| Rank | Word | Open placement types in d169 | Order types |
|---:|---|---:|---:|
| 1 | LLLLLLRLRR, stacked hall | 33 | 5 |
| 2 | LLLRLLLRLR, staircase band | 52 | 8 |
| 3 | LLLLLRLLRR, stacked hall | 67 | 11 |
| 4 | LLLLLLLRRR, spiral | 99 | 5 |
| 5 | LLLLRLLLRR, two-bank hall | 298 | 23 |

D169 counts pairs of position types with free lengths. D162 covers metric subfamilies within those entries. In its one-sided hall theorem, each stack rectangle must satisfy `8Ah ≤ cu` in the paper's notation. These are counts of ledger obligations, not of individual rooms left unlit. [D169 §3](../d169-review-d15r3/review.md) · [D162 §2](../d162-review-combs/review.md)

## First blocker: mask 6623, placement (1,6) to (7,5)

For any integer `m ≥ 1`, take four consecutive columns with x-levels `0,2,3,4,6`, common floor zero, and respective heights `16m,1,2,8m`. Use `S=(1,8m)` and `T=(5,4m)`. The top-to-bottom row mask is `#.../#..#/#.##/####`. Both marks are interior. The source lies on the supporting line of the right roof. In particular the construction includes the room with levels `0,1,2,8,16` at `m=1`.

**Vertical list.** Every path must cross the column `2<x<3` at height at most one. Both marks have height greater than one. Thus no path monotone in height joins them.

**Horizontal list.** Orient a putative x-monotone path from left to right. Let `λ=|dy/dx|`. The left mark is one horizontal unit from the first gate. Fold its developed ordinate into the strip of height `16m`. Passing the gate requires `dist(8m ± λ,32mℤ) ≤ 1` for some sign. Trace backward one horizontal unit from the target in its strip of height `8m`. Its gate requires `dist(4m ± λ,16mℤ) ≤ 2`, independently of all middle reflections. These are the closed, necessary versions of the signed gate rows.

Reduce the first row modulo `16m`. The two rows put λ within one of a signed `8m` and within two of a signed `4m` on that circle. Their minimum circular distance is `4m > 3`. No choice of integer winding, slope, or signs meets both rows. Rounding has no candidate, even before checking the middle gate.

**Why the 8052 stop applies.** In normalized y-coordinates the joining column has height `1/(16m)`. The two end marks remain at positive normalized heights. The missing move is a return that changes the terminal phase. The Ferrers proof uses a common one-pass row after rounding. D262 certifies unions of such itineraries. Here their full union misses an entire lattice family, including all later images. No solver call, room search or census was used. As on 8052, this proves failure of a certificate method; darkness would require ruling out the returning paths as well. [D262 generator](../d262-proof-generator/README.md) · [Reviewed 8052 obstruction](../d263-review-8052/review.md)

## Finite residual list at the stop

The following five rows specify all 33 d169 placements exactly. Doubled ranks are in the ledger frame and pairs are unordered. Coordinates `xᵢ,yᵢ` denote the successive supporting lines from zero. For the first two rows the profile gives widths from bottom to top, with common left wall. For the last three it gives heights from left to right, with common floor. Each entry still requires an all-length certificate beyond previously covered metric regions. Only the named 6623 placement has the two-list exclusion proved here.

| Mask | Pairs of ranks | Unresolved clearance obligation |
|---|---|---|
| 1631 (3) | `(i,7),(5,1)`, i=1..3 | Widths `x₃,x₂,x₁,x₂`. Match a chord through the intervening narrow row and into the bottom chamber past its shoulder. |
| 3679 (5) | `(i,7),(5,1)`, i=1..5 | Widths `x₃,x₂,x₁,x₃`. The top mark can lie beyond either shoulder. A single certificate must account for its entry into width `x₁` and its arrival in the bottom-right cell. |
| 6623 (7) | `(1,j),(7,5)`, j=1..7 | Heights `y₄,y₁,y₂,y₃`. The two end gates already exclude both one-pass lists for j=6 above; the other six ranks have no all-length certificate here. |
| 6591 (15) | `(1,i),(7,j)`, i=5..7, j=1..5 | Heights `y₄,y₂,y₁,y₃`. The step down to the low joining column is on the source side. The two end phases must match across it. |
| 5055 (3) | `(1,7),(7,j)`, j=1..3 | Heights `y₄,y₃,y₁,y₂`. Clear the source shoulder and the low joining column for target placements below, on, or above its roof level. |

[D169 exact placement ledger](../d169-review-d15r3/checks.log)
