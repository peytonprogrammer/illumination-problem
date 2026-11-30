# Light through a doorway with an invisible corner

A 20-wall family has an upper target invisible from the sealed doorway corner. Every opening of width (0<g<1) lights the specified source and target. The ray crosses beside the corner and approaches a vertical wall as the opening shrinks. The construction includes same-parity lattice pairs of unbounded normalized area.

![The sealed room and a reflected ray through an opening of width one half](doorway-upper-leg.png)

## The room and its invisible corner

Use the five unit squares with lower-left corners (0,0), (1,0), (1,−1), (2,−1), and (2,−2). Call their union P. Join P to its reflection across y=1 along the full edge from (0,1) to (2,1). In this sealed upper room choose the convex corner C=(1,−1) and the interior target T=(1,1).

Suppose a legal ray starts at C and reaches T. Unfold each wall reflection. Every mirror has an integer coordinate, so the developed displacement has two even coordinates. The ray enters the open northeast quadrant, so its displacement is nonzero. At least two primitive lattice steps separate its endpoints.

After the first primitive step the lattice point differs in parity from C. Folding the ray back into P preserves each coordinate modulo two. P has no interior lattice site. Its only smooth lattice boundary sites are (1,1) and (3,−1), both odd in both coordinates. Thus the first landing projects to a corner of P.

Only (0,1) and (2,1) become smooth when the reflected copy joins P. Any other projected corner stops the physical ray. At either smooth endpoint the ray reflects from a vertical wall and crosses the horizontal seam. Folding across the seam reverses the other velocity component. The projected ray therefore retraces its first primitive step to C. Both preimages of C are physical corners, distinct from T. This rules out every legal path from C. The argument adapts the [corner retracing proof](private-corner-series.md).

## Open the doorway

Take the lower box [0,2] × [0,3] with source S=(1,1). Translate the upper room so C moves to (2−g,3). Its target moves to (2−g,5). For 0<g<1 the rooms share the single interval [2−g,2] on y=3. The upper cells below that height lie at x≥3−g>2. The two disks glued along one boundary interval give a strictly simple polygon. The sealed upper room has six reflex corners. Each endpoint of the opening contributes one more, giving eight reflexes and 20 maximal walls.

Take d as the least member of {2+6k, 4+6k for k≥0} strictly greater than 2/g. Set

    e = 2(1+g)/(d+2),     u = g−e.

Launch right with horizontal speed e/2 and vertical speed of magnitude one. Start upward for d≡2 modulo six and downward for d≡4. The ray reaches the ceiling from below at time d. Since 2/g<d≤2/g+4,

    g > e ≥ g(1+g)/(1+3g) > g/2.

Its unfolded abscissa is 1+de/2=2+u. Folding at x=2 puts the crossing at 2−u, moving left. Earlier floor or ceiling visits have unfolded abscissa at most 2+u−3e/2<2 and greater than one. Earlier ceiling visits have abscissa at most 2+u−3e<2−g. Therefore the ray reflects at a smooth point of the right wall and enters the doorway for the first time at d.

The crossing lies e to the right of C. Two more units of upward travel take the ray left by e to T. The open segment stays inside the unit column immediately right of C. Its limit as g tends to zero runs along a wall and through a corner. This explains why checking only legal paths from C misses the construction.

For odd N≥3 take g=1/N and stretch the horizontal coordinate by N. The integer marks (N,1) and (2N−1,5) have the same parity. Horizontal wall lengths include N and 2N−1. A vertical wall has length one. Each axis therefore has wall-length gcd one. The normalized area is 16N. Axis scaling preserves specular reflection at horizontal and vertical walls.

## A sufficient condition for other rooms

Keep the single top opening (W−g,W) of a rectangular waiting chamber of height H. In upper coordinates centered at its translated corner, suppose T=(0,h) is interior. Assume the open rectangle (0,w) × (0,h) lies inside the upper room for some w>0. Assume also that the lower edge along the opening admits entry into this column.

**If h<2H, every interior lower source reaches T for every sufficiently small positive g.** Take the source (x,y) and write Δ=W−x. Choose the first ceiling time d=H−y+2Hk strictly greater than hΔ/g. Launch right and upward with horizontal speed e/h and vertical speed one, where

    e = h(Δ+g)/(d+h),     u = g−e.

Then 0<e<g. Since d−hΔ/g stays in (0,2H], the ratios e/g and u/g tend to one and zero, respectively. The final unfolded abscissa is W+u. Any earlier horizontal wall visit has abscissa at most W+u−He/h<W for small g. Any earlier ceiling visit has abscissa at most W+u−2He/h<W−g, since 2H/h>1. All earlier visits have abscissa at least x>0. After one smooth reflection on the right wall, the ray crosses e to the right of the upper corner. The final segment stays inside the stated column and ends at T. This proof gives a sufficient depth bound.

## An exact test when the sealed upper chamber is rectangular

Consider a lower W×H box and a sealed upper U×V rectangle on a common integer grid. Measure upper coordinates from the convex lip. Write (a,b) for the interior upper target. All dimensions and upper target coordinates here are integers. Positive unfolded target images have X=±a+2Ui and Y=±b+2Vj. For a legal upper path the previous [return-period criterion](doorway-resonant-return.md) is gcd(HX,WY)<2WH. It suffices for any lower source.

Put A=gcd(a,2U), B=gcd(b,2V). The minimum of gcd(HX,WY) over legal upper paths equals

    D = gcd(HA,WB).

Every image has cost divisible by D. To attain D, set M=HWUVAB. Choose a positive r congruent to a/A modulo 2U/A and coprime to M. The prescribed residue is coprime to its modulus. For each prime dividing M outside that modulus, prescribe residue one. The Chinese remainder theorem gives r. Likewise choose positive s congruent to b/B modulo 2V/B and coprime to Mr. Then X=Ar and Y=Bs give a positive target image. Coprimality gives gcd(HX,WY)=D and gcd(VX,UY)=gcd(VA,UB). The latter gcd is at most VA<UV. Along the developed segment the first positive simultaneous vertical and horizontal wall contact occurs at parameter UV/gcd(VX,UY)>1, with endpoint parameter one. Thus the path avoids every corner. In particular, D<2WH decides exactly when the strict return test has an upper witness.

Both alternatives in the previous fixed-path test can fail together. Take W=H=1, lower source (1/2,1/3), U=V=4, and upper target (2,2). The minimum cost is two, exactly the threshold. Every upper image has both coordinates congruent to two modulo four. Its primitive direction has two odd coordinates. Multiply lower coordinates by six. Every displacement from a signed source image to a corresponding upper-right corner has odd horizontal and even vertical components. Such a displacement cannot be parallel to an odd-odd primitive direction. This excludes the aligned launch for every fixed upper route as well. It concerns waiting on this specified side.

## A finite test for rational upper rooms

For a fixed rational room one can also decide whether either earlier condition admits a nonaxis upper path. Scale each axis to turn the lower box into an L×L square, choosing a common multiple so all marks and vertices are integral. For an upper displacement m(A,B) with (A,B) primitive, the short-return test becomes m<2L. A zero-phase launch exists precisely when, for some integer j and choices of source signs,

    j(A,B) ≡ (L,L)−(±x,±y)   modulo 2L.

The unfolded source and corner have integral coordinates. Bézout's identity forces any real scalar giving an integral displacement along (A,B) to be integral. Conversely the congruence realizes a lower launch, adding multiples of 2L to j to make time positive. Changing a component sign of the direction only changes a source sign, since L≡−L.

Unfold the upper room into its four-copy square-tiled translation surface. Label every lift of a physical corner and of the target, including the starting convex corner. Use the subgroup of integral determinant-one matrices with a lift preserving all labels, then intersect it with the principal congruence subgroup at level 2L. It has finite index. One can enumerate the finite action on square gluings, vertex labels, and matrix residues. This is the marked version of [Schmithüsen's origami algorithm](https://arxiv.org/abs/math/0401185).

The subgroup has finitely many orbits on oriented primitive vectors, since the full integral determinant-one group acts transitively. In each orbit choose a vector with both components nonzero. Powers of the horizontal and vertical unit shears lie in the subgroup and can move a representative off an axis. A label-preserving lift carries straight segments to straight segments, preserving the primitive step count and avoidance of physical corners. The component residues are fixed. Folding at the convex starting corner gives the physical northeast launch, with component signs absorbed as above.

For each representative, follow the ray from the regular lift of the convex lip. Record the vertex after each primitive step. Every possible target or corner contact occurs at such a step. Stop at a corner, a repeated directed regular vertex, or the first target hit. A regular vertex has a unique continuation in this direction. Later hits only increase m. Check the two tests at that first hit. This finite decision concerns the existence of a qualifying fixed upper path. The invisible-corner family shows that illumination can survive even when this decision is negative.

## Verification and remaining question

The [exact checker](doorway-upper-leg.py) counts walls, checks the tile sites, and replays the seven specified widths from 1/1000 to 99/100. It also checks three prescribed rectangular witnesses. The symbolic inequalities cover all real widths in the stated intervals. The proofs await independent review.

An unrestricted sight line from the sealed lip gives no automatic doorway clearance for a varying sequence of upper paths. A later bottom-wall hit can enter the doorway before the ray reaches the target. The proposed extension from one sight line to arbitrarily small lit openings therefore remains unproved. The unresolved geometric question is which targets admit paths from points approaching the corner along the opening, with compatible lower launch and first-crossing conditions.
