# A first doorway crossing from an L-shaped chamber

Every interior source in an L made of three congruent squares reaches every target in the previous moving interval for every opening width 0<g<1/128. The squares may have any common side a≥4. The bound is uniform over their size, the source, and the target. One version of the joined room has exactly 20 walls.

![Lower L, upper path, and a magnified pair of wall contacts at g=1/129](doorway-l-chamber.png)

## Geometry and scope

Keep the doorway (2−g,2) at physical height three. For the lower room measure x to the left and y downward from (2,3). Take the union of three closed a×a squares, then take its interior. The squares have lower coordinate indices C=(0,0), L=(1,0), and D=(0,1) in these inward coordinates. C adjoins both other squares.

For the upper room use the [previous staircase](doorway-offset.md). Its local origin is (2−g,3), with axes pointing right and up. The targets are T=(−λg,2) in upper coordinates, 1≤λ≤2. The previous rectangular proof depends on its two ceiling phases. The test here is whether tracking which square the ray visits can replace that argument.

With the full upper staircase the L adds one reflex corner, giving nine reflex corners and 22 walls. Removing the upper unit cell [1,2] × [−1,0] removes one reflex corner. The resulting room has eight reflex corners and 20 walls. Both rooms have the same sole doorway. The full upper room extends below the doorway only to its right, beyond the lower room. The upper path used below stays above doorway height after entry, so both versions work.

## Trace backward from the opening

Let e be the crossing distance from the left end of the opening, and u=g−e. Put B=(1+λ)g. For horizontal speed 1−δ per unit vertical speed, prescribe

    δ₋=(λ+1/8)g/4 < δ < (λ+1/4)g/4=δ₊.
    e=4δ−λg,     u=B−4δ.

Then g/8<e<g/4. The [upper construction](doorway-moving-target.md) enters the central band and reflects successively on its right wall, ceiling, and left wall. Its developed abscissa at travel four is e+4(1−δ)=4−λg, which folds to T.

Trace backward into the L. The ray starts at inward coordinates (u,0) and initially moves left and down in physical coordinates. In the unfolded grid its coordinates after vertical travel t are

    X=u+(1−δ)t=t−w(t),     Y=t,     w(t)=δt−u.

Only simultaneous crossings of vertical and horizontal grid lines can hit physical corners. Ordinary grid crossings pass into the adjacent square, or reflect at its wall. This is polygonal billiard unfolding with the physical square and the coordinate signs retained. [Masur and Tabachnikov, sections 1.3 and 1.4](https://math.uchicago.edu/~masur/handbook1.pdf)

Initially w is negative. It reaches zero before the first horizontal grid crossing because u/δ<4≤a. At Y=a the ray enters D through the edge shared with C, without having crossed a vertical grid line. Next consider the two successive strips 0<w<a and a<w<2a.

## The six-row schedule

The table gives the physical square and the two inward velocity signs. Row n starts at Y=na. “Before” and “after” refer to crossing the next vertical grid line within that row.

| n modulo 6 | First strip, before | First strip, after | Second strip, before | Second strip, after |
| --- | --- | --- | --- | --- |
| 0 | C−+ | C++ | L−+ | C−+ |
| 1 | D++ | D−+ | D−+ | D++ |
| 2 | D−− | D+− | D+− | D−− |
| 3 | C+− | L+− | C−− | C+− |
| 4 | L++ | L−+ | C++ | L++ |
| 5 | L−− | C−− | L+− | L−− |

To verify a column, start in D++ at n=1. At a vertical grid crossing, move to the neighbor in the first signed direction if it exists. Otherwise flip the first sign. Apply the same rule to the second coordinate at a horizontal grid crossing. Within either strip each full row crosses one vertical grid line before the next horizontal line. This gives the displayed period.

The row where w passes a skips its vertical crossing. From any first-strip “before” state, applying only the horizontal grid crossing gives the second-strip “before” state in the next row. This verifies the transition at all six possible positions. The construction below excludes a switch precisely at a grid vertex.

## Place any prescribed source on the ray

Choose a square containing the source, using either adjoining square for a point on an interior seam. In its local coordinates, a signed lift replaces a coordinate p by p for a positive sign and by a−p for a negative sign. The first “before” column contains two opposite sign choices for every square. Choose one giving lifted coordinates rₓ≥rᵧ. Define

    w₁=a−rₓ+rᵧ.

Then 0<w₁≤a. Equality to zero would place the source at a square vertex, and none is interior to the L. Use one of the following prescriptions.

- If w₁≥15a/32, choose the corresponding first-strip row n and terminal w=w₁. At time d=na+rᵧ the lifted abscissa in that square is a+rᵧ−w=rₓ. This is the part before the vertical crossing.
- If w₁<15a/32, reverse both signs. The second “after” column contains that signed square. Use its row n and the new ordinates r′ₓ=a−rₓ and r′ᵧ=a−rᵧ. Set w′=r′ᵧ−r′ₓ=a−w₁ and w=a+w′. At time d=na+r′ᵧ the lifted abscissa is r′ᵧ−w′=r′ₓ. This is the part after the vertical crossing.

Each d may increase by any multiple of 6a. At a shared edge the formulas use the common endpoint of the two square descriptions. A source on the diagonal w₁=a can end at the strip boundary. It cannot simultaneously be a grid vertex, since the source is interior.

To obtain the prescribed terminal value solve δ=(w+B)/(d+4). The open interval of feasible d has length

    (w+B) / [2g(λ+1/8)(λ+1/4)].

For the first strip this exceeds 6a, using w≥15a/32, λ≤2, and g<1/128. The smallest feasible d already exceeds 6a. At least one time therefore has the required row and ordinate.

For the second strip w>49a/32, so the interval exceeds 12a. Two successive feasible times differ by 6a. Switching strips at a grid vertex would require t*/a to be an integer, where t*=(a+B)/δ−4. The two values of t*/a differ by 6(a+B)/(w+B). This is strictly between three and four because w≤2a, w>49a/32, and B<a/16. Thus at least one candidate avoids the vertex. The initial crossing of zero and this possible crossing of a exhaust all intermediate grid-vertex risks.

## Exclude an earlier passage through the doorway

At a horizontal grid crossing in the first strip the unfolded local abscissa is a−w(t). The doorway belongs to C at inward height zero. The table permits that height in C only in row zero modulo six, with signs −+. The inward physical abscissa there is w(t). The first such return has t≥6a, so w(t)≥6aδ−u>g. All subsequent first-strip returns also miss the closed opening.

In the second strip the local abscissa at a horizontal grid crossing is 2a−w(t). Only row four modulo six, C++, can reach the doorway. Write b for any such grid time before the terminal source. Since d−b≥r′ᵧ≥w′, its inward physical abscissa satisfies

    2a−w(b)=a−w′+δ(d−b) ≥ a−w′+δw′ ≥ aδ > g.

The same bound covers sources arbitrarily close to the doorway. Thus the backward path reaches the specified source without reentering the opening. Reversing it gives a legal first entry at the required e. The prescribed upper trajectory completes the path.

## Verification and limitation

The [exact checker](doorway-l-chamber.py) rebuilds the table from the adjacency of the three squares. It then uses the [physical-wall tracer](doorway-offset.py) on explicit polygons with 22 and 20 maximal edges. All 74 replays pass. The 37 prescribed inputs include points in both arms, interior seams, diagonal endpoints, four distinct side lengths, and moving points near the doorway and reflex corner. A constructed example hits a grid vertex with the first candidate time and clears it with the second.

The proof uses the six-row schedule of this three-square L. Unequal arm lengths can change that schedule, and the universal one-cut theorem remains open. The argument awaits independent review.
