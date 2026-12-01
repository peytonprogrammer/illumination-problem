**Prediction before calculation.** I expect a bounded number of longitudinal returns when only the bottom chamber widens. The floor and its neighboring solid roof stay in place.

# Return counts when the bottom chamber widens

**Result, 2026-12-01.** Four vertical reversals suffice for every width, and some widths require all four. Count a return whenever the vertical velocity changes sign. Allow any number of horizontal reflections. If either axis can serve as the longitudinal axis, the sharp uniform bound is two.

Only the right wall of the bottom chamber moves. Its x-span is [8,8+w], with integer width w≥9. The other rows, from bottom to top, are [8,9], [0,9], and [0,2]. The y-supports remain (0,2,8,9,17). The marks remain S=(1,9) and T=(9,1). Width 9 recovers the original room. [Original two-return proof](mask5964-two-return.md)

| Bottom width | Minimum vertical returns k(w) | A path attaining it |
|---|---:|---|
| 9 does not divide w | 0 | Direct descent through both gates |
| 9 divides w and 135 does not divide w | 2 | Bottom floor and roof, or top roof and bottom floor |
| 135 divides w and 945 does not divide w | 3 | Bottom floor, roof, floor |
| 945 divides w | 4 | Two floor and roof cycles in the upper arm |

## One four-return lemma for every width

Launch from S with velocity (3,−2). The path has the following wall contacts and gate crossings. A gate row records the physical point after all preceding side reflections.

| Event | Point |
|---|---|
| First arm floor | (5/2,8) |
| First arm roof | (4,9) |
| Second arm floor | (11/2,8) |
| Second arm roof | (7,9) |
| Enter the narrow passage | (17/2,8) |
| Enter the bottom chamber | (17/2,2) |
| Reach T | (9,1) |

Both floor hits lie in (0,8). Both roof hits lie in (2,9). In the passage the ray travels nine horizontal units. Folding in width one takes its local coordinate from 1/2 to 1/2, now moving left. In the last unit of descent it moves 1/2 to the left wall and one unit right to T. All contacts are smooth. This fixed path uses only x≤9.

## Phase bounds for arbitrary paths

Write λ=|dx/dy|. Consider the **last** downward crossing of y=2 from the passage into the bottom chamber. Let b count the vertical reversals after that crossing. The ray travels vertically t=2b+1 before reaching T. Its local entry lies in [0,1), since x=9 is a reflex vertex. Its target has local abscissa 1. Unfolding the width-w chamber gives the necessary bound

    dist(tλ, 2wℤ) < 2.                                           (1)

This bound allows both entry signs, a smooth wall hit at x=8, and arbitrary transverse windings. Earlier exits and re-entries do not change it.

At the other end, if the ray reaches the passage directly from S on its first unit of descent, the width-nine fold gives

    dist(λ, 9+18ℤ) ≤ 2.                                          (2)

A second bound handles earlier excursions. If dist(λ,18ℤ)<2, no path with at most three vertical reversals can first enter the passage. To see this, start at the last downward departure from y=9 in the top cap before that entry, or at S for an initial descent. The departure has x≤2. From there the ray stays in the row [0,9] until it enters the passage. Each unsuccessful excursion from y=9 to y=8 and back uses two vertical reversals before another descent. With at most three reversals the final crossing follows at most three unit traversals of this row. Each traversal changes the physical abscissa by at most dist(λ,18ℤ), by the period and Lipschitz bound of the interval fold. The total change is strictly less than six. Entry requires x≥8.

These two necessary tests give all the lower bounds.

- If 9 divides w, a path with at most one return has b=0 or 1. For b=0, (1) puts λ within two of 18ℤ. For b=1 the return is at the bottom floor, so (2) applies. Equation (1) then puts λ within 2/3 of 6ℤ. Those centers are at least three from 9+18ℤ, exceeding the combined radii.
- If 135 divides w and the path has at most two returns, t is 1, 3, or 5. In each case 2w/t is a multiple of 18. Equation (1) gives dist(λ,18ℤ)<2, so the upper arm excludes the path.
- If 945 divides w and the path has at most three returns, t is 1, 3, 5, or 7. Again each 2w/t is a multiple of 18, with the same upper-arm obstruction.

## Paths attaining the smaller counts

Use the local transverse coordinate X=x−8 below the upper gate. Write r for its signed image at the lower gate, reduced modulo two into (−1,1). Both adjoining rows fold this interval about X=0. In the bottom chamber the fold is φ(z)=dist(z,2wℤ). A terminal image 2nw+1 folds to T. The endpoint condition is r+tλ=2nw+1. The constructions below choose n by a congruence. They require no direction search. [Gate and folding convention](mask5964-floor-return.md)

**Zero returns.** If 9 does not divide w, gcd(w,9) divides 3. Choose positive n with nw=9m+3 and set λ=18m+7+1/4. Launch right and down. The upper entry has X=1/4. At the lower gate, −7+7λ reduces to r=−1/4 modulo two. Then r+λ=2nw+1. Both gates clear, and the path reaches T during its first descent.

For the remaining constructions write w=9q.

**Two returns when 5 does not divide q.** Choose positive n with nq=5m+2. Set λ=18m+22/3 and launch right and down. The upper entry and the signed lower entry are both 1/3. Then r+5λ=90m+37=2nw+1. At the floor the developed coordinate is 36m+15, which cannot lie in wℤ because it is 6 modulo nine. At the roof the coordinate is 72m+89/3. It is nonintegral, and its distance from 18ℤ exceeds one. Since 2wℤ is contained in 18ℤ, the roof hit clears the opening. This extends the width-nine witness. [Original wall contacts](mask5964-two-return.md)

**Two returns when 3 does not divide q.** Choose positive n with nq=3m+1. Set λ=18m+6+4/13 and launch right and **up**. The top-cap round trip has vertical travel 16 in width two. At the roof the developed abscissa 1+8λ is nonintegral. On return to y=9, the abscissa 1+16λ reduces to 25/13 modulo four, with the ray moving right. The next descent reaches y=8 at X=3/13. At y=2 the signed phase 25/13−8+7λ reduces to r=1/13 modulo two. One floor reflection gives r+3λ=54m+19=2nw+1. Its floor contact has nonintegral developed abscissa r+2λ. Together the two constructions cover every multiple of nine outside 135ℤ.

**Three returns when 7 does not divide q.** Choose positive n with nq=7m+3. Set λ=18m+55/7 and launch right and down. At the upper gate X=6/7. At the lower gate −7+7λ is even, so r=0. The contact at (8,2) lies inside a straight vertical wall. The ray reflects there and continues downward. Now r+7λ=126m+55=2nw+1. The two floor contacts and the roof contact have developed abscissas 2λ, 6λ and 4λ, respectively. All are nonintegral. The distance of 4λ from 18ℤ is 32/7, so the roof hit clears the opening. This supplies the third row of the table.

## If either axis can supply the returns

The minimum is zero when 9 does not divide w and two when 9 divides w. For the upper bound, transpose the original width-nine two-return path and reverse its traversal. Its largest x-coordinate is nine, attained at the mark. Moving the far wall leaves the path intact. [Width-nine witness](mask5964-two-return.md)

For the lower bound, any x-monotone path stays in x≤9. So does a path whose only x-reversal is a minimum. Both would already work at width nine, where the phase obstruction excludes them. For a single x-maximum, orient the path from T toward S. It must enter x>9 and return across x=9 at a height in [0,2]. Put ρ=|dy/dx|. The last unit approaching S in the left column requires dist(ρ,18ℤ)<2 by the width-nine terminal gate. The unit from x=9 to x=8 folds in the height-nine column. It can change height by less than two. Its exit gate starts at height eight. This excludes the remaining single x-reversal at every width. [Original one-return obstruction](mask5964-floor-return.md#counterexample-to-a-universal-single-return)

## Exact checks on named widths

The exact tracer verified these five prescribed displacements. Each reaches (9,1) regularly. The final column includes side-wall reflections. [Replay routine](check_terminal_return.py)

| Width | Initial developed displacement | Vertical returns | Total reflections |
|---:|---|---:|---:|
| 10 | (490,−8) | 0 | 380 |
| 9 | (88,−12) | 2 | 50 |
| 45 | (1568,26) | 2 | 856 |
| 135 | (1622,−14) | 3 | 717 |
| 945 | (18,−12) | 4 | 14 |

## What widening decides

Restricting every longitudinal return to the bottom chamber produces genuine growth. For any B≥0, take w divisible by nine times every odd integer through 2B+1. For b≤B, (1) forces dist(λ,18ℤ)<2. A direct upper-arm entry must also satisfy (2), which excludes that phase. Thus this restricted itinerary needs more than B returns if it succeeds.

Allowing returns in the fixed arm gives the sharp bound four for this entire width family. The bounded construction keeps the word-by-word route open on this test. Its hypotheses fix both marks and all other gaps. The remaining staircase-band charts still require all-length proofs. [Coverage ledger](staircase-band-coverage.md)
