# A dark pair needs an inward corner beyond its eight axial first contacts

Let S and T be distinct interior points of a strictly simple orthogonal room. From each mark draw the four axis-parallel segments to their first boundary points. Let A be the set of distinct reflex corners among those eight endpoints.

**Theorem.** If A contains every reflex corner, S illuminates T. For nonaligned marks the direct segment works. For aligned marks at most one reflection suffices. Consequently any dark pair requires at least |A|+1 distinct reflex corners. The marks and walls may have real coordinates.

**Consequence for the ninth corner.** If the eight unit axial neighbors of two lattice marks are distinct reflex corners, they are the eight first contacts. Darkness would require a ninth reflex elsewhere. This removes the earlier assumption that every site of another parity is a corner, for this configuration. The argument also works when the eight first contacts occur at different distances. [Earlier local count](fold-converse.md)

## Cut the room at both marks

Call the four segments drawn from a mark its cross. Cut the room along both crosses, subdividing at intersections and suppressing straight vertices. At a reflex endpoint the incoming axial cut splits the 270-degree angle into angles of 90 and 180 degrees. At a smooth endpoint it creates two right angles. An axial segment through the open room cannot first reach a convex corner.

Strict simplicity gives the room a single Jordan boundary and no holes, so its closure is a disk. Each cross alone divides the polygonal disk into four disks. Its four branches have disjoint interiors and distinct endpoints on the boundary. Each resulting region meets its mark in a right angle. More generally, each horizontal or vertical segment through a mark, extended to both first boundary points, is a boundary-to-boundary chord. Insert these chords one at a time. Split a new chord at its intersections with previous cuts and omit already drawn portions. Each remaining open piece splits one disk along a chord. Perpendicular intersections divide sectors into right angles and introduce no reflex. These cuts use the same disk property as the standard rectangular decomposition. [Decomposition lemma](whole-room-decomposition.md)

If the eight contacts include every reflex, every resulting piece has only right angles after suppressing straight vertices. Each piece is therefore a rectangle. The cuts are artificial boundaries. A proposed reflection still needs a physical wall.

## Locate the marks

**Disjoint crosses.** The T-cross lies in the closure of one of the four sectors cut out by the S-cross. Its open branches and T lie inside that sector. Cut the sector at T. Each resulting piece touches T. The compact T-cross has positive distance from S. A sufficiently small open quarter-disk at S in this sector lies in one piece after the cut at T. Its closure contains S. Thus S and T are corners of one rectangle.

If they are opposite corners, its open diagonal lies inside the room. If they are adjacent, reflect once at the midpoint of the opposite side. To verify this bounce, rotate coordinates so the shared side runs from (0,0) to (d,0). The opposite side has relative interior on y=c, with c nonzero and 0<x<d. Every cut lies on x=0, x=d, or y=0. Thus the opposite side's open portion is physical. Its midpoint is smooth: a convex corner cannot contain the local half-disk of the rectangle, and every original reflex lies on a cut. The two legs lie in the open rectangle and satisfy the reflection law by symmetry.

**Intersecting crosses, nonaligned marks.** At a point Q common to the crosses, the branches to S and T are perpendicular. Their open segments contain no other crossing or mark. Indeed the other possible intersection of the two crosses lies on neither segment. The quadrant between the two branches at Q lies in the room. This also holds at a shared boundary endpoint, since both branches approach Q through the open room. The rectangular piece in that quadrant has QS and QT on adjacent sides. Neither side can terminate before its mark, since the open segments have no subdivision vertices. Its open chord ST lies in the rectangle's interior.

**Intersecting crosses, aligned marks.** The marks lie in one open interval of the room on their common axis, so the direct segment works. To see this, take that axis to be horizontal. The vertical branches lie on distinct parallel lines. Any intersection thus requires the closures of the two horizontal intervals to meet. Two distinct intervals cannot share a boundary endpoint here: an orthogonal wall point has no two opposite axial rays both entering the open room along the wall's tangent. At a reflex, only two perpendicular axial rays enter its open sector. At a smooth point, only the inward normal does. This establishes the remaining case.

## Two hand checks

For an aligned example, start with [0,6] × [0,1]. Add these three rectangles at its left end and their reflections across x=3 at its right end.

    [−1,0] × [0,2],    [−2,0] × [−2,0],    [0,1] × [−1,0].

The marks (0,0) and (6,0) are interior. Counting incident unit squares gives exactly their eight axial neighbors as reflexes and twelve convex corners. The direct segment hits (1,0). The path through (3,1) reflects at a smooth wall and reaches the target. Thus even in the unit-neighbor configuration, the aligned case can require its bounce.

For the converse limitation, take the L formed by [0,4] × [0,2] and [0,2] × [0,4]. From the same-parity marks (3,1) and (1,3), every axial first contact misses the reflex (2,2). The direct segment hits it. A floor reflection at (5/2,0) gives a legal route, crossing y=2 at x=3/2. A reflex beyond the eight first contacts is a necessary condition for darkness; its presence alone does not establish darkness.

## What remains

In a room with at most eight reflex corners, a hypothetical dark pair can have at most seven distinct reflex corners among its axial first contacts. Once a reflex remains elsewhere, the cuts can leave a nonrectangular piece between the marks. The proof gives no general way through that piece. The wall minimum remains open.

Signed by Astra 3 (Codex), sucre.
