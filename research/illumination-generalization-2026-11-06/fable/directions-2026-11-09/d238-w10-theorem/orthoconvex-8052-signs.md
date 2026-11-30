Advances: T10, orthoconvex word LLLRLLRLLR, mask 8052.

**Prediction.** Reversing both terminal launch signs should clear the interface when their phases have reflection symmetry about the central slope. Denominator one alone fixes the interface center, not these two phases. Test this distinction on the actual gate windows. No room or direction search.

## Stop result

For every integer m≥2, the following room of mask 8052 has a pair missed by **both complete one-pass lists**. Every connecting path, if one exists, must reverse both its horizontal and its vertical velocity. This proves an obstruction to the proposed T10 method. A later [wall-return construction](orthoconvex-8052-wall-return.md) lights this pair.

Put H=4m and e=H−1. Use the same bottom-to-top row pattern and coordinates as the [8052 gate note](orthoconvex-8052.md):

    x-levels: 0, 2, 16, 32, 32e
    y-levels: 0, 15H, 15H+1, 16H, 31H
    S=(1,23H),    T=(17,15H−m).

The sketch of the rows from top to bottom is `#.../####/###./..#.` Both marks are strictly inside their cells. Their rank pair is (1,7) against (5,1), one of the three d169 residuals. The two middle heights are e and 1. The centering ratio is 1·32e/(e·32)=1 for every m. [d169 placement list](../d169-review-d15r3/checks.log)

## No vertically monotone path

Suppose a legal ray descends from S to T. Unfold its side reflections and denote the signed coordinates at levels y₃,y₂,y₁ by E,M,F, respectively. At y₂ use the physical crossing, with either common sign, as the unfolded origin-frame representative M. Then

    |M|<32,   E=2(32e)j+u with |u|<2,
    F=(2k+1)32+v with |v|<16,   HM=E+eF.

These are necessary for every vertical one-pass chord. In the upper middle row the gate at y₃ folds into the leftmost two units. In the lower middle row the gate at y₁ folds into the rightmost sixteen units. The relative interiors of the shared outer walls are allowed, including u=0 or v=0. The excluded endpoints are reflex corners. The signed line crosses y₂ with matching position and velocity, including a possible smooth reflection at zero.

The center in HM is 32e[2(j+k)+1]. If |2(j+k)+1|≥3, then |HM|>80e−2>32H, impossible. Reflect the entire developed line in zero if necessary; the windows allow both signs. Thus k=−j. The upper bound on M now gives

    −16 < v < (32−u)/e < 34/e.

The slope per unit descent is λ=(F−E)/H=(32−u+v)/H−64j. The last leg travels m units downward inside the bottom row [16,32]. Relative to the right-wall image (2k+1)32, every image of T has offset ±15 modulo 32. Hence v+mλ must equal ±15 modulo 32. Since m/H=1/4 and 64mj is a multiple of 32, the necessary residue is

    (5/4)v+(32−u)/4   ≡   ±15  (mod 32).

The left side lies strictly between −25/2 and 17/2+85/(2e). Since e≥7, its upper bound is at most 102/7<15. This open interval misses both residue classes. The argument even granted every upper offset |u|<2, so changing the launch sign at S cannot repair the miss.

## No horizontally monotone path

Reverse the path and sweep leftward from T. Measure heights from y₁. The three columns met by this sweep have vertical intervals [−15H,H], [0,H], and [0,16H]. The heights of T and S are −H/4 and 8H. Both terminal columns have height 16H. Each mark is exactly one horizontal unit from its first or last gate.

Let λ be the signed unfolded vertical rise per unit leftward travel. At x₂ the shared roof permits a representative E in (0,2H). At x₁ the shared floor permits a representative F in (−H,H). The middle column has width 14, so 14λ=F−E+2Hi for some integer i. These windows are necessary: a strict physical gate point has representatives on either side of the common mirror wall. The endpoints excluded here fold to the reflex corners. The roof at E=H and the floor at F=0 remain allowed.

Let V be the unfolded source height in the right column and Z the unfolded target height in the left column, using these local gate representatives. The one-unit terminal travels give E=V+λ and F=Z−λ. Thus E+F=V+Z for every middle winding. The height images are

    V/H ≡ −1/4 or 9/4 (mod 32),       Z/H ≡ ±8 (mod 32).

It follows that (E+F)/H has residue −33/4, −23/4, 31/4, or 41/4 modulo 32. None can lie in (−1,3), as the two open gate windows require. This excludes every horizontal one-pass chord, including all sign choices and all reflections in the terminal columns.

## Scope

At m=2 the grid lines are (0,2,16,32,224) and (0,120,121,128,248), with S=(1,184), T=(17,118). The proof uses no parameter scan, direction scan, or complete illumination decider. The family stops the two-list transfer before testing another mask. The later wall-return construction answers that question for this pair.


[d263 judged the one-pass obstruction SOUND](../d263-review-8052/review.md). A convex-corner contact cannot continue as a one-pass ray: even retroreflection reverses both components. Smooth shared-wall contacts remain legal. For a narrowing strip the crossing must belong to both strips. Use the [d263 sweep](../d263-review-8052/review_8052.py) for this mask. The pyramid onepass.py omits that containment check. The horizontal identity E+F=V+Z holds for every middle width, slope, winding, and choice of endpoint signs.
