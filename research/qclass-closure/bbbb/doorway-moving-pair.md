# One opening bound for every lower source

In the [original 20-wall room](doorway-offset.md), every interior point of the lower box reaches every target in the following interval:

    0 < g < 1/128,    1 ≤ λ ≤ 2,    T = (−λg, 2) in upper coordinates.

The lower box is [0,2] × [0,3]. The upper coordinates start at the doorway corner (2−g,3), so the physical target is (2−g−λg,5). The opening is (2−g,2) on the lower ceiling. The same threshold works if either source coordinate approaches a wall at any rate as g decreases.

## Why the fixed-source proof needs a second launch

The [previous construction](doorway-moving-target.md) fixes S=(1,1). At reference slope one, an unfolded ray from that source has a favorable ceiling phase. A moving source can place an earlier ceiling visit close to the wrong end of the same opening. The test is whether reversing both initial velocity signs gives enough clearance without changing the required upper trajectory.

Write e for the entry distance from the left end, and u=g−e for the distance from the right end. As before, prescribe horizontal speed s=1−δ per unit vertical speed. The upper route reaches T if

    g/8 < e < g/4,    δ = (λg+e)/4.

Define δ₋=(λ+1/8)g/4 and δ₊=(λ+1/4)g/4. In particular, 12δ₋>2g.

## Choose between two launches

Let S=(x,y). Unfold the lower box in both coordinates. The horizontal phase has period four, and folds to physical x=2 at phase two. Start by considering a rightward, upward launch. Within its first twelve units of vertical travel, its ceiling times are 3−y and 9−y. At reference speed one their horizontal phases differ by two modulo four. At one of these times d₀, the residue θ=(x+d₀−2) mod 4 belongs to [1,3]. Call the other time t. At an endpoint tie either choice works.

Starting leftward and downward gives the complementary horizontal chart X=−x. Its corresponding ceiling times are 12−d₀ and 12−t. Its residue is 4−θ. For the two choices, the proposed lower bounds on clearance are

    2−θ+tδ₋,      2−(4−θ)+(12−t)δ₋.

Their sum is 12δ₋. Choose the larger one. Use θ, d₀, and t for that choice, and X for its signed source abscissa. This guarantees

    2−θ+tδ₋ ≥ 6δ₋ > g.

Here t is the first ceiling visit in the other residue class modulo twelve. All ceiling visits belong to one of these two classes.

## Match the target and exclude earlier entry

Choose d=d₀+12k so that

    δ = [θ+(1+λ)g]/(d+4)     lies in (δ₋,δ₊).

The admissible interval for d+4 has length

    [θ+(1+λ)g] / [2g(λ+1/8)(λ+1/4)] > 12.

This bound uses θ≥1, λ≤2, and g<1/128. The lower endpoint exceeds 16, so the interval gives k≥0. Set e=4δ−λg and u=g−e. The identity dδ=θ+u makes the final horizontal phase X+d(1−δ) congruent to 2−u modulo four. The ray arrives moving right and upward.

Consider an earlier ceiling visit at time b>0. Define z=θ−bδ=(d−b)δ−u. Since b<d, one has −g<z<θ≤3.

- If b≡d₀ modulo twelve, its phase is 2+z modulo four. Here d−b≥12, so z≥12δ−u>g. Since z<3 and g<1, its distance from phase two modulo four exceeds g.
- Otherwise its phase is z modulo four. Here b≥t, so z≤θ−tδ<2−g by the launch choice. The lower bound z>−g keeps it away from the other end of the same forbidden phase interval.

Thus every earlier ceiling visit misses the closed doorway. The calculation uses formal rectangular unfolding, which can pass through corners. To obtain a legal path, take the last such corner at time c if one occurs. Each folded coordinate retraces symmetrically about c. If 2c>d, time 2c−d would give an earlier visit to the doorway. Equality would put the source in the opening. Hence 2c<d. At time 2c the ray revisits S with both original velocity signs reversed. Launch there and retain the suffix. It reaches the same first entry and has no corner hits.

## Finish the upper trajectory

After entry the developed upper abscissa at vertical travel v is e+v(1−δ). At v=1 it lies strictly between zero and one because 3e<λg. The ray enters the central band. At v=3 the developed abscissa lies strictly between two and three. After reflecting at the right wall, the ray reaches the solid left part of the ceiling and turns downward. It then reflects from the left wall. At v=4 its abscissa folds from 4−λg to −λg at height two. The three wall hits are smooth. This path makes exactly one vertical reversal in the upper room, which the [midpoint obstruction](doorway-offset.md) requires throughout the target interval.

## Checks and scope

The [checker](doorway-moving-pair.py) chooses the launch by the displayed inequalities and replays it against the physical walls. All 25 prescribed cases pass, including 18 with both source coordinates one or two opening widths from the corner. Another source approaches the corner at rates g² and g³. Both complementary launches occur in the checks. A prescribed source forces a formal floor corner at time 185 before a planned crossing at time 602. Dropping the excursion gives a legal lower path of duration 232. The preceding [physical-wall tracer](doorway-offset.py) also passes its original cases with its original default source.

Uniformity over all lower sources comes from the complementary ceiling times. The proof assumes the full rectangular lower box, the specified upper target interval, and this room geometry. The argument awaits independent review.
