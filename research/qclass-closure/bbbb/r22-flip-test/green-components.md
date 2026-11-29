# A 17-candidate packing must group green corners

At least two of R22's three green corners must lie in the same remaining region after removing 17 candidate quadrilaterals. This statement concerns every triangulation. It uses the [three-color angle bound](extension-proof.md). The deduction below awaits independent review.

Each removed quadrilateral has two triangles. Its perimeter joins a red or blue mark to an uncolored corner at each edge. Split point contacts into separate boundary occurrences when forming regions. Every boundary cycle alternates marks and uncolored corners. Green sites are interior. Call a green site shielded when no triangle at that site shares an edge with a triangle containing red or blue.

## The cost of a lone green site

A region containing exactly one green site G needs at least four triangles. If G is shielded, it needs at least six.

Let F, I, and B count triangles, interior vertices, and boundary sides. Then F = 2I+B−2χ, and B is even. A region with F≤4 and I≥1 must be a disk. A region with two boundary components would have at least four boundary sides and χ≤0.

A straight loop edge in a disk encloses more than π of curvature on the side away from the outer boundary. Gauss–Bonnet gives enclosed curvature π plus the positive interior angle at the base of the loop. For F≤4 the disk has at most two interior vertices. A loop based at G could enclose at most one other vertex, whose curvature is at most π. Thus no such loop occurs. The angle at G is π and each triangle angle is strictly smaller. At least two distinct faces contain G. A boundary mark supplies a different face, giving F≥4 by parity.

Suppose F=4 and G is shielded. There must be a neutral face, containing no red, blue, or green vertex. Indeed, follow adjacent faces from G to a face containing a boundary mark. Shielding prevents the first marked face from meeting a green face along that edge. Consequently the four faces consist of two green faces, one neutral face, and one face containing a red or blue mark. Only the last face can meet the boundary. Thus B=2 and I=2.

Write Q and A for the mark and corner on this digon boundary. The marked triangle uses both Q–A sides. Its third side is a loop A–A. A Q–Q side would require another incident face containing Q. The A–A loop encloses the green pole and the other interior vertex. Their total curvature exceeds π, so both must be convex corners of curvature π. The angle at A inside the loop is exactly π.

The disk inside the loop therefore has straight boundary and two cone points of angle π. Its orienting double cover branches at the two cone points. This cover is a flat annulus with straight boundary and no singularities. Doubling the annulus across the boundary gives a flat torus, so the annulus is a Euclidean cylinder. The deck half-turn exchanges its rims and fixes the lifts of the two poles at mid-height. This is the two-pole pocket geometry described by [Athreya, Eskin, and Zorich, section 4.11](https://archive.numdam.org/articles/10.24033/asens.2310/).

Let L be the boundary length. Unfold the marked triangle at the rim. Its base spans the full interval of length L. Put Q at height −d, the base at zero, and the green lift at height h>0. The developed images of this green lift are spaced L apart. Lines from Q to them cross the base line at spacing Ld/(d+h), strictly less than L. One crosses the open base, inside the triangle. From there it stays inside the cylinder until it reaches green. This would give a corner-free segment from Q to G, contradicting the [fold obstruction](extension-proof.md). Four faces cannot shield a lone green site.

## The two cases left

Seventeen candidates use 34 of the 48 triangles. The previous angle bound shields at least two green sites. Three separate green regions would therefore require at least 6+6+4=16 triangles, exceeding the 14 available. This also applies when 17 candidates are selected from a triangulation with 18.

If two greens share a region and the third is alone, the two-green region has at most ten faces. Its limit drops to eight when the lone green is shielded. If all three greens share a region, that region has at most fourteen faces. These are necessary conditions. A local arrangement must also extend to the actual doubled room.

The existing control triangulations check the sharp singleton counts. Removing the 14 candidate quadrilaterals from the verified construction leaves three separate four-face green regions. Removing the ten pairs from the fully shielded control leaves separate green regions of six, eight, and ten faces. The six-face lower bound is attained. Both counts use the face components of the saved [replay](verify.py) and [shielded control](extension-shielded-flips.txt).
