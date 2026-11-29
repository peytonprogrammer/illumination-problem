# How many diagonal flips can one corner block?

In any straight triangulation of the doubled room, a dark pair has at most two blocked source-to-target flips per reflex corner. This is a local upper bound. A lower bound on the number of available flips remains open.

## The angle count

Glue two copies of a strictly simple orthogonal room along corresponding walls. The result is a flat sphere away from the physical corners. Their total angles are π at convex corners and 3π at reflex corners. Mark every corner and both copies of each interior endpoint. Color the source copies red and the target copies blue. Use exactly these vertices for a straight triangulation, allowing geodesic edges to cross the glued walls. Straight segments on the double project to legal reflected paths when their interiors avoid corners. For background on straight triangulations and flips, see [Disarlo, Randecker, and Tang, sections 2 and 4](https://arxiv.org/pdf/1810.00961).

Call a shared triangle side a candidate when its two opposite vertices are red and blue. Suppose the pair is dark.

1. Both endpoints of the side are uncolored. A colored endpoint would already have an edge to the opposite color.
2. Develop the two triangles across the side. If their union is strictly convex, its other diagonal gives a legal chord. Thus the angle at one endpoint is at least π. Both can't reach π since the other two angles are positive. Charge the side to this unique endpoint. The argument uses the two abstract triangles before any boundary identifications.
3. At a charged endpoint, the sector consists of the two triangle angles incident to the candidate. Different such sectors have disjoint interiors in the cyclic link. Each contributing face has precisely one colored vertex, hence only one side opposite a colored vertex.
4. Each sector starts on an edge to red and ends on an edge to blue, or conversely. A single sector can't fill the whole link because its ends have different colors. A convex corner therefore receives no charge. At a reflex, three charges would have to fill all 3π, with exactly π each. The colors would switch three times around a circle. That is impossible.

If K counts candidates and r counts reflex corners, K ≤ 2r. The proof also applies when a side is a loop, by distinguishing incidences in the cyclic link. The bound holds separately in each triangulation. Adding counts from different triangulations can count the same angles repeatedly.

A triangulation with 17 candidates would therefore certify illumination at r ≤ 8. This is a sufficient condition. Many lit pairs already have a direct edge and need no such certificate. The analogy with planar graph discharging is the transfer of each failed local operation to one named vertex with a fixed capacity.

## Two checks on the 22-wall example

Use [the manuscript coordinates](../../../preprints/twenty-two-wall/manuscript.tex). Let S=(0,0), T=(2,2), A=(0,1), and C=(1,1). Triangles SAC and TAC have disjoint interiors in the room and share AC. The proposed diagonal ST runs exactly through C. The angle charged there is π. Include these triangles in both copies, triangulating the remaining planar regions. The two copies of AC charge the same physical reflex twice. Thus even the nine-reflex room attains the local capacity of two at a single corner.

I also tested whether triangulating the original room separately in both copies can yield 17 candidates in this example. My prediction was that too few physical corners see both endpoints directly. In a triangulation containing every wall, the sides from each candidate endpoint to red and blue project to direct segments. Each must first meet the physical boundary at that endpoint. This includes candidates on a glued wall.

For each of the 22 vertices v and each mark P, I intersected P+t(v−P), 0<t≤1, with all 22 closed boundary segments using rational arithmetic. I kept v when the minimum parameter was 1 for both marks. The complete intersection is (0,1), (1,1), and (1,2). All three are reflex vertices. Hence a wall-respecting triangulation has at most six candidates in this dark room. The six is an upper bound. The two explicit candidates establish a lower bound of two.

## Research decision

The first calibration for this proposed proof is whether one unrestricted triangulation of R22 can exhibit 17 candidates. Its nine private-corner witnesses use separate directions. Simultaneous disjointness is additional information. A positive result would justify asking what forces such a packing in a minimal counterexample. An upper bound below 17 would end this threshold argument as an explanation of the sharp example. The universal 20-wall theorem stays open.

The closest earlier test [released one corner at a time](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d244-private-blockers/README.md). This count also admits strictly concave quadrilaterals, whose two marked arms don't continue through the charged corner in one direction. The compatibility requirement here is that the triangles fit in one triangulation. The angle argument and checks are the author's derivation and have no independent review.
