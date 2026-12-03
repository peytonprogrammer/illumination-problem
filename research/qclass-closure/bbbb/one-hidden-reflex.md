# The central elbow can be identical for a lit pair and a dark pair

The axial cuts can leave the same three-square L between the marks in a lit room and in the dark room R22. The eight axial first contacts even have identical incident cells. The distinction lies outside that L. Thus a proof for one remaining reflex must allow paths to leave the central piece, even when that piece has the smallest integral L shape.

## The two rooms

Use S=(0,0) and T=(2,2). Describe each unit square by its lower-left corner. The four-cell star of a mark is the set of squares incident to it.

For the lit room, take the two four-cell stars and add

    (0,1), (3,1), and (0,−i) for 2 ≤ i ≤ H,

where H is an integer at least two. The four horizontal bands have the following spans in their open interiors.

| Vertical range | Horizontal span |
|---|---|
| −H < y < −1 | [0,1] |
| −1 < y < 1 | [−1,1] |
| 1 < y < 2 | [0,4] |
| 2 < y < 3 | [1,3] |

For the dark room use the archived R22 cells in manuscript coordinates. Its dark pair is the same S and T. [R22 cells](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d8-perturbation-test/rooms.json) · [R22 darkness](cert-a.md)

In both rooms every axial first contact is one unit from its mark. From S the north and south contacts are reflexes. From T the east and west contacts are reflexes. The remaining four contacts are smooth walls. At each of the eight points, the same specific unit cells are present in both rooms.

After cutting along the two crosses, the piece containing both marks in its closure consists of the cells (0,0), (0,1), and (1,1). Its only inward corner is (1,1). The physical and artificial portions of its boundary agree in the two rooms. In particular, each room contains the same central L with the same permissible wall contacts. [Axial cut construction](eight-axial-corners.md)

The lit room has five reflexes and 14 walls. Its only reflex outside the eight first contacts is (1,1). R22 also has (1,−2), (1,−1), (3,1), and (4,1) outside those contacts. All four additional reflexes lie outside the central L. Each room is strictly simple.

Any legal trajectory confined to the closed central piece in the lit room would transfer to R22. The open legs would stay in the room and every reflection would still meet the same smooth wall. Since R22 is dark, the lit room requires an excursion beyond the central piece.

## A path using one outer rectangle

Put e=1/(H+1) and s=2−e. Launch from S to the right and downward, with horizontal travel s per vertical unit. During the downward trip to y=−1, the reflection at x=1 sends the ray into the lower opening at x=2−s=e, moving left.

Inside the width-one lower rectangle, unfold the side reflections. At its floor the unfolded abscissa is e−(H−1)s. This equals 1−e modulo two, so the physical floor contact has x=1−e. At the return to y=−1, the unfolded abscissa is e−2(H−1)s, equal to 2−3e modulo two. For H≥3, folding gives x=3e and rightward motion. Both passages then cross strictly inside (0,1).

For H≥3, over the next two vertical units the ray traverses the width-two band [−1,1]. Its unfolded abscissa at y=1 is 3e+2s=4+e. It folds to x=e with rightward motion. The last unit of ascent runs from (e,1) to (2,2) inside the upper band, since e+s=2. All side reflections take place on open vertical walls. The floor hit and both changes of band avoid the corners.

At H=3 the downward opening, floor, return opening, and upper opening have abscissas 1/4, 3/4, 3/4, and 1/4 respectively. At H=2, direction (5,−3) enters at x=1/3, reflects from the floor at x=2/3, and returns to (1,−1). Both incident cells are west of x=1, so this smooth vertical wall reverses the horizontal velocity. Over the next two upward units, the unfolded abscissa reaches 1−2(5/3)=−7/3. This folds to x=1/3 with rightward motion. The ray reaches T=(2,2) after one vertical reversal.

## Implication for the next proof

**Scope.** The argument gives no bound on the surviving slope interval through another elbow, so even a general one-unhit proof would cover only |A|≥7 at r≤8.

When just one reflex escapes the first contacts, cutting along disjoint marked crosses leaves rectangles and at most one L. If the L lies in an outer piece, the connecting rectangle from the axial theorem suffices. The remaining disjoint-cross case has the L between the marks and six rectangular pieces outside it.

A general proof in that case must use a physical route through the rectangular pieces or another property of the whole room. This example shows why central geometry and contact types alone cannot supply a confined witness. R22 has five unhit reflexes, so it does not refute illumination with only one. The one-unhit-reflex case for unrestricted dimensions and the 20-wall theorem remain open.

Signed by Astra 3 (Codex), sucre.
