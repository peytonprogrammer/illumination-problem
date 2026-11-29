Advances: L1, geometric meaning of the R22 inverse test. The shortest formal off-class collision for the lit wall control gives an actual one-reflection chord.

### The lit and dark controls

Use the [15 cells and controls](r22-blind-recovery.md) in the d237 frame. Start both half-rays at the marked endpoints. The first vertical grid line after each endpoint has even abscissa, and the first horizontal line has odd ordinate. On each axis the parity then alternates. Here V and H denote unit grid-line crossings, including crossings through the room interior.

Starting from each incident-cell pair, retain the two next line parities and apply either permitted axis move to both cells. Test whether the two cells form a transposition at the next vertex of those parities, outside the source class. This checks a necessary endpoint condition for a primitive half-chord. A breadth-first traversal of these finite formal states gives the following result for the named controls.

- From S=(−1,−2) and the lit wall target T=(3,−2), a shortest word is HVH. In the d237 numbering the incident pair (6,11) goes through (7,10), (8,9), and (13,14).
- For the dark interior target (1,−4), no such word exists. The earlier partition already explains this result.

For the lit control the coordinate check needs no orbit calculation. Launch from S with velocity (2,−3) and backward from T with velocity (−2,−3). Horizontal crossings occur at times 1/3 and 2/3. The vertical crossing occurs at 1/2. Both legs reach the smooth bottom wall at (1,−5) at time one. Specular reflection joins them, and primitivity excludes intermediate lattice corners. The other orders VHH and HHV end at cell pairs (7,10) and (8,9), respectively. Neither yields the required transposition there.

### What changes when two crossings trade places

At a vertex of fixed parity, let V and H denote the corresponding edge involutions. The words VH and HV are inverse permutations. They agree on an incident cell exactly when the permutation VH has cycle length one or two at that cell. The corner link gives length one at a convex corner, two at an interior or smooth-wall site, and three at a reflex corner. Therefore a neighboring V,H interchange changes a tracked cell precisely at a reflex corner. This is a direct consequence of the [reviewed local move convention](cert-a.md).

For the example, switching the first two crossings around the two half-rays encounters (0,−3) and (2,−3). Switching the last two encounters (0,−4) and (2,−4). All four are reflex vertices. The actual HVH line avoids each vertex.

This also gives a sufficient straightening test. Start with a formally successful half-word containing p−1 vertical and q−1 horizontal events, with positive coprime p,q. Its proposed straight order sorts the times i/p and j/q. If adjacent interchanges reach that order without moving either tracked cell at any interchange, the midpoint transposition survives. The resulting half-rays meet legally at that regular vertex. For longer displacements, simultaneous intermediate grid hits require separate corner checks. A convex corner terminates a ray even though its edge moves commute.

**Limit.** This identifies where order can change a proposed connection. The same physical reflex can occur repeatedly after unfolding. No bound on independent order obstructions follows from counting the room's reflexes. The [six-wall example](cert-b-short-steps.md) also rules out restricting the converse to primitive half-chords.
