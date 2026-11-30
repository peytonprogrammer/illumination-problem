Advances: L1, a necessary geometric condition for the triangulation approach. The general area and wall bounds remain open.

# A local shortest path through one reflex

A blocked candidate supplies two straight legs that meet at one reflex corner. Their union locally minimizes length, including at the corner.

In the [angle count](cross-field-obstruction.md), the two triangle angles at the charged corner sum to an angle θ with π ≤ θ < 2π. The other sector has angle 3π−θ > π. A path through the apex of a Euclidean cone locally minimizes length if both sectors have angle at least π. To see this, cut either sector along the two legs. Any shortcut missing the apex would straighten to a Euclidean chord. A chord missing the origin subtends strictly less than π there. Equivalently, a competing curve crossing a radial direction opposite its starting ray already pays the cost of passing through the apex, by the triangle inequality. The legs have disjoint interiors because they belong to the two incident faces. Each leg avoids the other marked vertices.

This suggests a necessary test on an arbitrary doubled room. At each reflex, record the incoming directions of straight, corner-free legs from each mark. A candidate requires a red and a blue leg whose two angular gaps are both at least π. A positive result still needs disjoint legs and a pair of triangles around a shared side. This angular test also accepts strict inequalities on both sides. The one-corner release tested in earlier work imposes a separate alignment requirement.

## Test on the serial staircase

Use the [known dark family](private-corner-series.md). The even parameter j ≥ 2 gives 12j−2 walls. Take S=(1,1) and T=(j+1,1−j). The Euclidean segment lies on x+y=2 and consists of diagonals of the j cells with lower left corner (i+1,−i), 0 ≤ i < j. Its j−1 intermediate junctions each have three incident cells, hence are reflex corners. Projection from the double preserves path length. The segment attains the Euclidean distance between the marks. Therefore every global minimizer over choices of endpoint copies projects to this segment and hits those j−1 corners.

Nevertheless, each of the j distinct reflexes Cᵢ=(i,1−i), 1 ≤ i ≤ j, supports a locally minimizing path with exactly one corner. Use S in the first copy and T in the second. Draw each leg directly to Cᵢ. Apart from the endpoints, each segment stays in 1 < x+y < 2. At each interior column interface x=h, the tile contains the full opening 1−h < y < 2−h. Within a column, convexity fills the interval between crossings. The vertical and horizontal end legs lie along interior cell seams. No open leg meets another corner or either mark. The two legs have disjoint interiors because they occupy different copies.

At Cᵢ the southwest quadrant is missing. Measure angles in either copy from the south ray toward east, north, then west. The S leg has angle in [π,5π/4), and the T leg has angle in (π/4,π/2]. Across the south seam their gap is the sum, strictly between 5π/4 and 7π/4. The other gap equals 3π minus this sum and satisfies the same bounds. This proves local minimality for every i and j. These paths touch a forbidden corner. They do not illuminate T.

The [rational boundary-intersection check](first-candidate-staircase.py) gives a further distinction. In the 70- and 94-wall controls, the complete set of corners directly visible from both marks is exactly the j points Cᵢ. Any candidate in a triangulation containing every physical wall would need two such endpoints. Their joining line is x+y=1, and both marks lie on the same side. An interior side has both faces in one copy. A side on a physical wall must be horizontal or vertical. Neither possibility works. A straight side confined to one copy cannot be a loop. Thus these controls have zero candidates in any triangulation containing every wall. Unrestricted triangulations can cross walls.

## What the angle test requires for rational marks

For rational interior marks, the angular condition alone is equivalent to visibility of a common reflex. Visibility here allows ordinary reflections before reaching the corner. The legs may cross each other later.

Scale to integral coordinates. The labeled square-tiled unfolding has a finite-index affine derivative group fixing both marked fibers and the corner labels. The [earlier cone-direction argument](eight-stop-consult.md) proves that each orbit of directions is dense on the full 6π link of the four-copy unfolding. Projecting that link onto the doubled room gives density on its 3π link. A single leg from a marked lift to the reflex therefore supplies legs in every open angular interval there. The affine maps preserve straightness and the avoidance of labeled vertices. For a dark pair, truncate a leg at its first physical mark when traveling outward from the reflex. This preserves its color since an intervening opposite mark would give a legal shot between the marks.

Fix one source leg. If the target sees the same reflex, choose a target leg with angular difference strictly between π and 2π on the doubled room. Both angular gaps exceed π. This proves the assertion for separate legs. Their union may intersect itself elsewhere. The argument neither constructs triangles nor extends directly to arbitrary real marks.

## Research decision

For rational marks, test whether disjoint sets of visible reflex corners force illumination with at most eight reflexes. Each mark of a dark pair sees at least one reflex directly. Indeed, a shortest path in the closed planar room to the other mark would already give direct light unless it met a corner. Its first corner must be reflex, since the room near a convex vertex permits a strictly shorter chord. The missing step is overlap between the two sets, allowing reflections. A common reflex would settle the angular test. A triangulation candidate would still require disjoint legs and two compatible faces. The derivation and finite visibility checks have no independent review.
