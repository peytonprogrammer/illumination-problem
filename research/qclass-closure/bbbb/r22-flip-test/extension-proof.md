# What has to change to reach 17?

A 17-candidate triangulation of the doubled 22-wall room must replace **at least five** of the 14 quadrilaterals in the verified construction. Retaining any 12 keeps the maximum at 14. Here retaining a quadrilateral means keeping both of its specified straight triangles. These bounds allow arbitrary new straight edges, winding numbers, and triangulations elsewhere. The unrestricted range remains 14 through 18.

## A competing use of corner angle

Color the two source lifts red and the two target lifts blue. Color the three convex corners at (0,−2), (0,2), and (4,2) green. Any segment between different colors has a physical corner in its open interior. For red and blue this follows from the known darkness theorem. For green, the same folding proof applies up to arrival at the target corner.

In detail, the red, blue, and green sites fold onto three distinct even-even sites of the five-square staircase. Any developed segment between them takes an even number of primitive lattice steps. At an odd step the staircase has a corner. A legal open segment upstairs can continue there only at a smooth seam endpoint, where the folded path reverses. The next step therefore returns to the preceding even landing in the staircase. This argument also follows from the local-degree and retracing proof on the doubled staircase. [Fold construction and seam behavior](../../../../preprints/twenty-two-wall/manuscript.tex) · [Cover formulation](../fp-certificate-theorem.md)

Call an edge a mixed contact when the opposite tips of its two incident triangles have different colors. Both ends of the edge must be uncolored. Otherwise one of the existing triangle edges joins different colors. The earlier angle argument assigns each mixed contact to a unique reflex corner. Its sector uses at least π there. Different assigned sectors have disjoint interiors because a contributing triangle has just one colored tip.

Three assigned sectors must fill the corner's entire 3π. Each uses exactly π. Their bounding spokes make a closed walk of three color changes. It uses each of red, blue, and green once around the corner. Both contacts involving green use the **same spoke to the same green vertex**.

Consequently 17 red-blue contacts allow at most two other mixed contacts. Eight of the nine reflexes already have two red-blue contacts and cannot accept another color. Any other contacts must use the ninth reflex. Thus at least two green sites have no mixed contact with red or blue. At 18, all three have none.

The 14-candidate construction has six green contacts, two at each green site. An exact control shields all three sites and still has ten red-blue candidates. Shielding alone therefore permits a substantial packing. [Control and corner checks](extension-geometry.log)

## The exchange calculation

The 14 quadrilaterals use 28 of the 48 triangles. Cutting along them gives six connected regions. Only three contain both red and blue. Each of these has four faces, one interior green pole, and no legal first flip. The relative straight flip graph is connected, so its triangulation is fixed as long as the surrounding sides stay in place. This uses Theorem 4 of Disarlo, Randecker, and Tang. [Relative flip connectivity](https://arxiv.org/pdf/1810.00961)

For each choice of released quadrilaterals the checker cuts along the retained faces. New red-blue contacts can only lie within individual remaining regions. A retained face already uses its unique side opposite a colored tip. Each region with no legal internal flip also stays fixed. The checker counts fixed red-blue and green contacts, then bounds additions in each remaining region.

* At a reflex, a run of available triangle angles of total θ admits at most floor(θ/π) disjoint charged sectors. The checker counts half-turn crossings with integer determinants. An existing green contact leaves space for at most one red-blue charge at that reflex. A finite cut calculation combines the regional and per-corner capacities.
* Green sites force unused faces. Take the union of the faces incident to green sites, splitting point contacts into separate boundary occurrences. Every green site is interior. A component with j green sites has at least 2j−1 faces by Euler's formula with nonempty boundary. A component containing only one green site needs at least two faces. A one-face disk with an interior vertex would give its sole triangle angle at that vertex the full cone angle π. Thus g green sites require at least 2g−floor(g/2) faces unavailable for red-blue pairing.
* Each triangle has positive integral doubled area. The whole room has doubled area 60 and 48 faces. Any adjacent pair has total doubled area at most 14. In a region with f faces and doubled area f+e, the local bound is e+2.
* The region checker reduces developed edge vectors modulo a prime greater than e+2. A legal flip must give two positive new area residues summing to the old total. The test allows spurious flips, which only enlarge its upper bound. Canonical relabeling fixes a boundary side and identifies half-turn chart choices and determinant-one linear changes over the field. Those operations preserve every transition test. Zero-area faces and edges joining different colors are excluded. Relative flip connectivity puts every actual completion inside this finite relaxation. Only exhausted orbits supply bounds. At the state cap, the checker uses the separate face and angle bounds.

All 14 single releases and all 91 double releases give an upper bound of 14. Among the 364 triple releases, 355 give 14, four give 15, and five give 16. The original 14 remain available in each test. These counts give upper bounds on completions. [Zero through three releases](extension-followup.log)

Of the 1,001 four-release choices, the first screen excludes 994 from reaching 17. Five of the seven remaining regional orbits close at four new candidates, with ten retained. The two arithmetic cases below complete the test. [Four-release screen](extension-four.log) · [Regional orbit runs](extension-large.log) · [Additional modulus](extension-large17.log)

## The two remaining regions

The checker numbers the quadrilaterals 0 through 13 by the half-edge order in the replay. In each exceptional case, the large region must supply at least seven new pairs. The only mixed-color region outside it is rigid and supplies no new red-blue pair. Two fixed green contacts already use the allowance for 17. Thus no additional green contact is possible in the large region. [Geometry and labels](extension-geometry.log)

Suppose a completion supplies those seven or more pairs. Remove their faces. Every remaining boundary side lies on the perimeter of a retained or newly removed pair. It joins a colored mark to an uncolored corner. Normalize the components by splitting boundary point contacts. Each boundary cycle alternates between the two vertex types. Each component has an even face count and at least one face containing a colored mark.

Consider a component D with a green vertex. A face containing green cannot meet a face containing red or blue along an edge. Such a meeting would be an additional green contact. Since D is connected through faces, D must also contain a **neutral face** with none of the three colors. Thus D has at least three faces, hence at least four. Both exceptional regions have two interior green vertices. With at most six leftover faces they must lie in the same component D.

Write F, I, and B for its face count, interior vertex count, and boundary side count. Euler's formula gives F = 2I+B−2χ. Each boundary cycle has at least two sides. With two green vertices and F≤6, D is a disk. Four faces force two interior vertices and a digon boundary. Six faces allow either two interior vertices and four boundary sides, or three interior vertices and a digon boundary.

**Releases 0, 2, 5, 8.** The large region has 18 faces. At most four remain after seven pairs. D is a digon with one boundary mark Q, one uncolored boundary corner A, and exactly two green interior vertices. Its neutral face has all three vertices at A. In particular, it has an internal straight loop from A to itself. This simple loop bounds a disk within D. Its interior angle at A is positive. Gauss–Bonnet therefore requires more than π of curvature inside that disk. It encloses both green poles.

In lattice coordinates, transport around a green pole acts by a half-turn about an even-even point. The product for these two poles is a translation in 4ℤ². The developed loop therefore has at least three intermediate lattice points. They are distinct unmarked points in the large region, since a triangulation edge has embedded, vertex-free interior. Pick's formula leaves only two such points. This excludes the loop.

**Releases 4, 7, 8, 12.** The large region has 20 faces and only one unmarked interior lattice point. At most six faces remain after seven pairs. D has at most two distinct uncolored, nongreen vertices in either disk configuration above. Its neutral triangle therefore contains a loop. The loop's two ends have the same coordinate parity, so it consumes the only unmarked point. An edge between green vertices would need another such point, including if both ends were the same green vertex.

Each green vertex has total angle π. It needs at least two incident triangles. With no green-green edge, these require four distinct green faces. Together with a neutral face and a colored face, they use all six. Only the colored face can meet the boundary, so B=2. This face takes both boundary spokes Q–A. Its third side must be A–A. A Q–Q side would require another colored incident face. The A–A loop encloses both green vertices and the third interior vertex W.

Transport around those three corners acts by a half-turn. Its center has the parity of W, since the other two centers are even-even. The midpoint of the developed A–A loop is that center. The possible interior corners W have parities (1,0) and (1,1). The only unmarked interior point has parity (0,1). In the original triangulation it lies in a primitive-sided triangle of doubled area three. It is the centroid, since its three subtriangles each have doubled area one. The three vertex parities give (0,1) for the centroid. This excludes the second loop.

For both point budgets, summing Pick's formula over faces gives twice the number of unmarked interior lattice sites as regional doubled area minus face count minus unmarked boundary incidences. The checker verifies these inputs directly from the original witness.

## Replay and scope

Run the following commands in this directory. The Python and C++ enumeration methods use the same relaxation. The two final disk arguments are mathematical deductions from the checked geometry.

```sh
python3 extension_geometry.py
python3 extension_test.py 3 8000
python3 extension_threshold.py 4
c++ -O3 -std=c++17 extension_fast.cpp -o /tmp/r22-extension
python3 extension_four_check.py /tmp/r22-extension 250000
python3 extension_four_check.py /tmp/r22-extension 500000 17
```

The exchange obstruction concerns the specified 14 quadrilaterals. The three-color constraint applies to every triangulation of R22. Neither proves that 17 is impossible. The arithmetic proof and computational bounds have no independent mathematical review.
