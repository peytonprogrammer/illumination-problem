# First doorway crossing with a continuously moving end wall

Every interior lower source reaches every target in the specified moving interval whenever 0<g≤1/24 and the horizontal end wall shifts by at most g. The bound includes both signs of the displacement and all real values between them. The result holds for the trimmed 20-wall room and the full 22-wall room.

## Geometry

Use the [four-square L and upper staircase](doorway-long-arm.md). In lower coordinates measured left and down from the physical corner (2,3), the lower room has two horizontal bands. The band 0<y<a has width L=3a+ε. The band a<y<2a has width a. The thickness a can be any real number at least four. The opening on y=0 has inward abscissas between zero and g.

The physical target is (2−g−τ,5), where τ=λg and 1≤λ≤2. The upper room is fixed relative to its moving doorway corner. The wall shift ε can be any real number with |ε|≤g. These ranges ensure that the sole doorway and the wall count remain as in the original construction.

For a backward ray from the opening, use horizontal speed 1−δ per unit vertical speed. Choose τ/4<δ<τ/3 and write

    e=4δ−τ,    B=g+τ,    u=g−e=B−4δ.

The ray starts at inward abscissa u. In forward time it enters e to the right of the upper corner. The [upper route](doorway-moving-target.md) reflects successively at the right wall, ceiling, and left wall. Indeed its developed abscissa e+v(1−δ) belongs to (0,1) at travel v=1 and to (2,3) at v=3. At v=4 the abscissa folds from 4−τ to −τ, at height two.

## Develop each horizontal band

Within a band of width l, horizontal motion is the straight coordinate folded modulo 2l into [0,l]. Use this folding throughout the row, including excursions beyond the tile named below. It accounts for reflections at the actual, shifted end wall. [Masur and Tabachnikov, sections 1.3 and 1.4](https://math.uchicago.edu/~masur/handbook1.pdf)

The four tiles are C and H₁, H₂ across the wide band, and D across the narrow band. Only H₂ has width a+ε. Row n spans vertical travel na through (n+1)a. The following chart specifies a reference tile and the two inward velocity signs. The column h counts earlier H₂ rows within this cycle. The last column gives the physical abscissa at the row start under the clearance inequalities proved below.

| r in n=8k+r | Tile and signs | h | Inward height at row start | Physical abscissa |
| ---: | --- | ---: | ---: | --- |
| 1 | D++ | 0 | a | abs(ξ) |
| 2 | D−− | 0 | 2a | a−abs(ξ) |
| 3 | C+− | 0 | a | abs(ξ) |
| 4 | H₁++ | 0 | 0 | a+ξ |
| 5 | H₂+− | 0 | a | 2a+ξ |
| 6 | H₂−+ | 1 | 0 | L−abs(ξ) |
| 7 | H₁−− | 2 | a | 2a−ξ |
| 8 | C−+ | 2 | 0 | a−ξ |

Write hₙ=2k+h. The signed starting edge of the reference tile has developed abscissa Eₙ=(n−1)a+hₙε. This follows by adding each successive reference tile's physical width, starting with E₁=0. In row n, take the developed coordinate u+(1−δ)t−Eₙ. Measure it from the reference tile's left edge for a positive horizontal sign, or from its right edge in the opposite direction. Fold into the width of the entire horizontal band. The vertical coordinate traverses the row in the stated sign.

At its starting time t=na the developed coordinate relative to Eₙ is ξ=a−Wₙ, where

    Wₙ=naδ−u+hₙε.

One full cycle changes hₙ by two. This gives an exact horizontal displacement correction 2ε per eight rows. The table defines a proposed trajectory. Its compatibility at each row transition still requires the clearance check below.

## Hit a prescribed source

Choose either tile containing the source if it lies on an interior seam. Within a tile of width l, opposite signed local coordinates replace (rₓ,rᵧ) by (l−rₓ,a−rᵧ). Choose the row whose pair satisfies rₓ−rᵧ≤(l−a)/2. Such a choice exists because the two differences sum to l−a. In particular, both choices remain available to test even if the source lies in material added beyond x=3a.

Set d₀=ra+rᵧ and w=a+rᵧ−rₓ. The endpoint has the required signed local coordinates at some d=d₀+8ak if

    δ(d+4)=w+B−hₙε.

Substitute η=ε/(4a), H=(d₀+4)/(4a)−h, and M=w+B+Hε. The endpoint equation becomes

    (δ+η)(d+4)=M.

The table gives −1/4≤H≤7/4. If ε≤0, the orientation choice gives w≥a, so M≥a because B≥2g. If ε≥0, w≥a−ε/2 and H≥−1/4, which again gives M≥a for ε≤g.

Since |η|≤τ/16, both allowed endpoints for δ+η are positive. The open interval of admissible d has length

    M(τ/12) / [(τ/4+η)(τ/3+η)] ≥ 64a/(95τ) > 8a.

The last inequality uses τ≤1/12. The lower endpoint M/(τ/3+η)−4 exceeds 9a, so k can be chosen nonnegative. Pick a time from the required progression. The resulting δ solves the endpoint equation exactly. This argument makes no arithmetic assumption on ε/a.

## Check every row transition and the doorway

The first row level has W₁=aδ−u>0 because aδ>g. From level n to n+1 the increment of W is aδ, with an additional ε when the reference tile is H₂. Both increments are positive even for ε=−g. At the terminal row the endpoint equation gives

    Wₙ=a+(1−δ)rᵧ−rₓ ≤ 2a−aδ < 2a−g.

Therefore every visited row starts with −a+g<ξ<a. Before row one, the ray simply travels from (u,0) to (a−W₁,a) inside C.

The physical positions in the table follow by folding. Equivalently, the outgoing side of the preceding chart and the incoming side of the new chart give the same fold near their common signed edge. The following checks specify the interval on which this identification is valid.

- At rows one and three, both bands fold the horizontal coordinate to abs(ξ)<a. The ray passes through the shared section. If ξ=0, it reflects at the smooth wall x=0 while crossing the artificial row line.
- At row five, W₅=5aδ−u>4g on the first cycle and increases on subsequent cycles. Hence 2a+ξ lies strictly between a and L. At row seven the bounds on ξ put 2a−ξ strictly between a and L. These visits reflect from the solid ledge at height a and avoid its endpoints.
- At row four, g<a+ξ<2a<L. At row eight, a−ξ=Wₙ is at least 8aδ−u+2ε>g and less than 2a. At row six, L−abs(ξ)>L−a>g. These visits miss the closed doorway.
- At rows two and six the adjacent horizontal charts have the same fold about a or L. Only ξ=0 can give a convex corner. Between row levels the vertical coordinate stays in an open band, which contains no polygon corners.

If the formal path hits a convex corner, take its first such time b. Formal continuation reverses both velocity signs and retraces the earlier segment. If 2b<d, the ray would revisit the doorway before reaching the source. Equality would put the interior source in the doorway. Therefore 0<2b−d<b. End the backward path there, when it first retraces to the source, and reverse that legal prefix. No corner reflection remains. Without a convex hit, reverse the original path at d. In both cases the forward ray enters the doorway for the first time at exactly the offset needed upstairs.

## An outward displacement larger than the opening

The same construction works when 0<g≤1/128 and 0≤ε≤a√g/8. Here M≥a−3ε/4>3a/4. Since τ≤1/64 and τ≥g,

    τ/3+η ≤ (1/24+1/32)√τ < √τ/12.

Both factors in the timing denominator are positive and smaller than √τ/12. The interval for d has length greater than 12M>8a, and its lower endpoint exceeds 9a. All row increments are positive. Rows five and seven lie below L because L≥3a, and the remaining clearance checks still apply. Thus the positive displacement can exceed the opening by an arbitrarily large factor as g decreases. The allowed displacement still tends to zero for fixed a.

## Checks and limitation

The [exact checker](doorway-moving-wall.py) computes the row and speed, then traces against the maximal physical walls of both polygons. It checks the target, the sole crossing, and the three upper reflections. All 264 replays pass. The 132 inputs include both displacement endpoints at g=1/24, both ends of the moving target interval, thin added tip material, and sources on interior seams. Two prescribed moving-wall cases force a smooth vertex-level encounter and a convex hit requiring truncation. Additional outward cases attain ε=a√g/8.

The proofs await independent review. A fixed positive displacement as g tends to zero is a distinct regime. For fixed a and ε>0, this timing interval has length of order g, while admissible times remain 8a apart. This construction alone gives no uniform intersection there. The fixed interval of arm lengths and the general 20-wall theorem remain open.
