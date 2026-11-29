# R22 is the unique normalized 22-wall FP room

**Theorem (proof pending independent review).** For distinct interior same-class marks in a strictly simple orthogonal lattice room, FP at 22 walls forces R22 and its known marked pair, up to lattice symmetry. This proof uses the [census-free threshold argument](fp-sharp-area.md) and no room enumeration. D52 previously obtained a computational uniqueness result for its fold search. [D52, summary and scope](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d52-fold-enumeration/memo.md)

### The five blocks

Use the canonical cell partition, its four edge involutions, and the notation of the threshold proof. Here r=9. If k=1, the two marks force eight distinct axial reflex neighbors. At the eastern and western neighbors of one mark, the third incident cell forces an eastern and a western diagonal reflex. These are distinct from one another and from all eight axial neighbors by parity. Hence k>1.

For k=2 every upstairs degree-three point lies over a quotient degree-three point, and every such point has two unramified preimages. Thus r would be even. Since z≥3 and kz≤9, the remaining possibility is k=z=3. The sphere count q=2m−2−2z and 2q≤m give m=4 or 5.

If m=4, then q=0. If the marked pole a has a 3-cycle, only its one fixed label is accessible to a regular marked lift. Separation is impossible. Otherwise its permutation is the identity. All pole permutations are even, so the four edge involutions have the same sign. They cannot all be even: the even involutions of four letters lie in the Klein four group and cannot produce a 3-cycle. Thus they are transpositions. The two edge involutions at a coincide, and their orbits have sizes 2,1,1. The incident labels of an interior mark form one such orbit. Two separated marks therefore require one with a singleton orbit. Its four cells would have one label, exceeding block size three.

For m=5, q=2. Both transpositions lie over a, giving type (2,2,1). The other poles each have one 3-cycle. The two edge involutions at a commute since their product squares to the identity. They fix its unique singleton label. A mark there would require four cells in one block. Separation now requires the two marks to occupy different transposition cycles, so both involutions preserve each cycle. On each pair precisely one involution swaps the two labels. Neither involution is the identity: at the adjacent off-class pole using that involution, the product would itself be an involution instead of a 3-cycle. Thus one swaps the first pair and the other swaps the second. All four edge involutions have the same sign, because every pole permutation is even. An odd involution on five letters is a single transposition. This establishes the full quotient edge description.

### Three copies and two possible shapes

Take one vertex for each label and one edge for each of the four transpositions. Connectedness of the room gives a connected graph. Five vertices and four edges make it a tree. Each edge lifts to a bijective matching between its two three-cell blocks. Keeping only adjacencies between different labels therefore gives three disjoint copies of this tree: lift the unique paths from a root label, starting at each of its three cells.

Each copy is an embedded five-cell shape in the physical room. The edge colors specify axis and wall-line parity. Once a root cell is placed, its coordinate parities determine the physical direction of every next edge. Thus copies differ only by translation and coordinate sign changes. No extra side contact can occur inside a copy: distinct labels sharing a side must be exchanged by that side’s involution, hence joined by their matching edge.

The abstract tree counts its own right-angle turns. Of the four vertical-horizontal edge pairs, those at a are disjoint. At each other pole, their product is a 3-cycle, so they share exactly one label. This gives exactly three unordered perpendicular edge pairs incident at cells. Two edges of the same axis at a cell point in opposite directions.

* A path on five cells must turn at all three internal cells. Reversing a previous horizontal or vertical direction after one intervening step would complete a unit square, giving an extra side contact. The path therefore makes a monotone staircase.
* A degree-four center gives four perpendicular pairs, so it is impossible. The remaining degree pattern has a degree-three center and a degree-two neighbor. The center accounts for two turns. Put its neighbors west, east and north. Extending the north stem with a turn would complete a square. Extending a side arm toward the north would also complete a square. Up to reflection, the sole remaining shape has cells (−1,0), (0,0), (1,0), (0,1), (1,−1), the F pentomino.

### The marked walls force the gluing

At each mark the four incident cells use one pair of labels. Across one axis they swap, and across the perpendicular axis they stay fixed. Hence two adjacent cells form a matching edge in one copy, and the other two form the same edge in a second copy. The mark is a smooth wall point of each copy. The two copies are reflections across that wall: the labeled two-cell edge fixes the tangential orientation, and its images lie on opposite sides. The marked walls for the two different label pairs are perpendicular. In any copy, the smooth point for each pair is determined by the edge color at a: exactly one endpoint of that pair’s shared unit edge has parity a.

Three copies supply the two pairs of copies used at the two marks. These pairs cannot coincide. The same label-preserving placement between two copies cannot be reflection in two perpendicular lines. Indeed each copy spans the plane, so a placement is determined by its labeled cell centers. The two pairs therefore have exactly one common copy. It contains both marked wall positions. The other copies must be its reflections in the corresponding walls.

For the F pentomino the only smooth lattice wall sites are (0,0) and (2,0). Reflecting across the floor y=0 at the first site overlaps the cells (1,0) and (1,−1) of the central copy. Disjointness excludes this gluing.

Take the staircase with cells (0,0), (1,0), (1,−1), (2,−1), (2,−2). Its two smooth wall sites are (1,1) and (3,−1). Their walls y=1 and x=3 support the whole copy. Reflection in each wall produces the two disjoint outer copies. The resulting 15 cells and the former wall marks are R22 and its marked pair. Folding back supplies FP. This exhausts the equality case without using any census verdict. [R22 control and certificate proof](cert-a.md)
