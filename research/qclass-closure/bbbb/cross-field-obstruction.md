# How many diagonal flips can one corner block?

In any straight triangulation of the doubled room, a dark pair has at most two blocked source-to-target flips per reflex corner. This is a local upper bound. A lower bound on the number of available flips remains open.

The [17-candidate test](#the-17-candidate-test) below gives a verified construction with 14 and an upper bound of 16 for a restricted class. A [follow-up exchange test](r22-flip-test/extension-proof.md) shows that reaching 17 requires replacing at least five of the specified quadrilaterals.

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

## The 17-candidate test

One unrestricted R22 triangulation has 14 candidate sides. All nine reflex corners receive a charge. Five receive two, and four receive one. The unrestricted maximum lies between 14 and 18. The existence of 17 remains open.

### The construction

The [certificate](r22-flip-test/fourteen.json) specifies 28 developed triangles. Each entry gives the physical mark, copy, and the two integer displacement vectors from that mark. The triangles in each pair share a side and have opposite-colored tips. The [geometric checker](r22-flip-test/check_packing.py) folds them into the 30 unit squares of the doubled room. It checks the marks, shared geodesics, opposite sides, and absence of interior overlaps using rational arithmetic. A [second checker](r22-flip-test/verify.py) starts from the room polygon and replays a [sequence of legal diagonal flips](r22-flip-test/fourteen-flips.txt.gz). It recovers all 48 faces of one triangulation and counts its candidates. Both checks pass. In manuscript coordinates the five twice-charged corners are (1,−2), (1,−1), (4,1), (3,2), and (1,2).

### An obstruction valid in every direction

Choose a rational direction. The doubled room splits into flat cylinders of parallel periodic trajectories. Include every physical corner and both lifts of both marks when cutting the cylinder boundaries. Suppose the triangulation contains every boundary segment of this decomposition. Then it has **at most 16 candidates**. Triangles can cross the original mirrors and wrap around a cylinder arbitrarily many times.

The count uses the four-copy translation cover. Its half-turn exchanges the two lifts of every triangle interior. An invariant open cylinder would contain a fixed point of the half-turn, which is impossible away from physical corners. Count on this cover and divide by two. After the cuts, every triangle in a cylinder has one side along a rim and its opposite tip on the other rim. A straight segment between two points on the same rim stays at that rim's height.

* Across a rim side, the two possible tips must come from the opposite rims of the two incident triangle positions. Count that side once if those rims admit opposite colors. An occurrence on each side has its own opposite rim, including when the same cylinder occurs twice.
* At an edge crossing the cylinder, opposite-colored tips must lie on the same rim. Marks on different rims already have a legal chord across the strip. For both tips to lie on one rim, they must flank the same vertex occurrence there. Its two adjacent rim sides specify this occurrence uniquely. At most one crossing edge serves that occurrence. Count occurrences flanked by opposite colors.

These are upper bounds. They can count choices that cannot coexist. The calculation uses cyclic rim lists, so repeated occurrences of one physical vertex each retain their position.

The [orbit checker](r22-flip-test/rim_orbit.py) applies these two counts in every state of the reviewed marked-square shear orbit. The two elementary integer shears generate all primitive directions. Canonical relabeling preserves square neighbors and endpoint labels. In each state the checker follows horizontal square cycles. It merges adjacent strips through rows containing no marked vertex. The two sides of each rim edge match through the square immediately above its first unit interval. Each edge has precisely two incident sides. [Underlying shear implementation](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d144-review-dyadic/checks.py)

| Cylinders on the doubled room | Marked states | Largest upper bound |
|---:|---:|---:|
| 1 | 540 | 16 |
| 3 | 540 | 16 |
| 5 | 1,134 | 9 |
| 7 | 252 | 8 |
| 8 | 126 | 6 |

The 2,592 states cover every rational direction. They count marked surfaces under shear, not distinct physical slopes. A [direct wall-tracing check](r22-flip-test/crosscheck_rims.py) reproduces the bound in 52 one-cylinder directions with both components from 1 through 29. In the manuscript directions (4,7) and (7,4), a separate [integer optimization](r22-flip-test/cylinder.py) finds an exact maximum of 10 when those rims are retained. [Orbit counts](r22-flip-test/rim_orbit.log)

The distinction matters even for the verified construction. A complete directional boundary uses 24 parallel edges on the double. Each convex corner supplies one outgoing germ, each reflex supplies three, and each marked lift supplies two. The 48 germs pair into 24 edges. The 14-candidate triangulation has at most 15 edges in any one direction. An upper bound for boundary-retaining triangulations therefore leaves unrestricted examples unresolved.

To replay the three main checks, run these commands in `r22-flip-test`:

```sh
python3 check_packing.py fourteen.json
python3 verify.py fourteen-flips.txt.gz
python3 rim_orbit.py
```

The construction search was heuristic. Only the restricted upper bound used exhaustive direction coverage. The proof and implementations have no independent mathematical review. The earlier separator work already identified the local flip test in 2026-11. This test adds simultaneous witnesses and an obstruction across a complete direction orbit.
