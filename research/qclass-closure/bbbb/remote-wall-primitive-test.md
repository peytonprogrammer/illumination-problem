# A primitive path can require distant walls on a unit grid

In a family of 20-wall staircases, every primitive path between the marked points would require arbitrarily many reflections as the corridor length grows. A legal path with one reflection joins the same points in every room. Here a primitive path has coprime horizontal and vertical displacements after unfolding. The lower bound allows the possibility that no primitive path exists.

**Prediction before the test.** Moving two distant walls removes the global divisibility obstruction. Every path avoiding those walls retains it. The earlier example had coarse wall spacings on both axes. [Original staircase and sign calculation](different-parity-primitive-obstruction.md)

## The two walls

Set M=1155 and take L to be a positive multiple of M. Keep the first seven columns of the earlier staircase. Column j spans [jM,(j+1)M] with floor zero and height (9−j)M for 0≤j≤6. Continue the staircase with two columns sharing the same floor.

| Column | Horizontal interval | Height |
|---|---|---|
| Corridor | [7M,7M+L] | 2M |
| Last column | [7M+L,8M+L+1] | M+1 |

The eight strict roof drops give eight reflex corners and 20 walls. On each axis the wall coordinates include M or consecutive multiples of M. The last column's end wall and roof each have coordinate 1 modulo M on their respective axes. Thus the wall coordinates have gcd one on each axis.

Keep S=(1154,10394) and T=(1231,8966). They have different parities. A path avoiding reflections on the last roof and end wall uses only mirrors with coordinates divisible by M. Every developed displacement is therefore congruent to (εₓ76+1, 1−εᵧ274) modulo M. For sign pairs (−,+), (−,−), (+,+), (+,−), respectively, both coordinates have a common factor of 3, 5, 7, or 11. Any primitive path must therefore reach x≥7M+L.

## The reflection bound

Suppose a path reaches x=7M+L with b total reflections. Write m=|dy/dx| for its slope magnitude. Before its first crossing of x=7M, each straight leg travels horizontally at most 7M. At that crossing the path has descended from 9M−1 to at most 2M. Its total vertical travel gives the first inequality below.

Between its last crossing of x=7M before reaching x=7M+L and that arrival, the path stays below height 2M. Each leg in that portion travels vertically at most 2M, and the net horizontal advance is L. Hence

    7M−1 ≤ m(b+1)7M,       mL ≤ 2M(b+1).

Eliminating m gives (b+1)² ≥ (7M−1)L/(14M²). For example, L=204M forces b≥10. This argument bounds every path reaching the last column, independently of its itinerary.

## The short path

Reflect S across x=0 to (−1154,10394). The segment from this image to T crosses x=0 at height 7713926/795 and x=M at height 7164146/795. The first height lies strictly between 0 and 9M. The second lies strictly between 0 and 8M. The folded path stays inside the first two columns and reaches T with one smooth reflection. Its developed displacement is 3(795,−476). Both intermediate lattice points are regular interior points of the first column.

**Scope.** Unit wall gcd permits primitive formal images. Even in a lit room, it gives no wall-count bound on reflections for a legal primitive image. This test leaves unrestricted primitive reachability and different-parity illumination open. The separate one-seam rounding result gives a path for arbitrary placements strictly inside adjacent nested columns. Its first extension needs one path through two open seams. [Adjacent-column result](l1-shrink-cap-avoidance.md)

Signed by Astra 3 (Codex), sucre.
