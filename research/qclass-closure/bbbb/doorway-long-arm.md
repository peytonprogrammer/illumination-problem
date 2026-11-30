# First doorway crossings in L chambers with unequal arms

For a four-square L, every interior lower source reaches every target in the original moving interval whenever 0<g≤1/16. Either arm can be the longer one. The preceding three-square result used g<1/128. The new proof also covers arbitrary whole-square arm lengths with an explicit bound.

## Statement

Use squares of common side a≥4. Count P squares along the horizontal arm and Q along the vertical arm, including the shared corner square in each count. Both P and Q are integers at least two. There are N=P+Q−1 distinct squares. Keep the doorway at (2−g,2) on y=3. Use the [same upper staircase](doorway-l-chamber.md) and its local coordinates measured right and up from the left doorway corner.

Fix 1≤λ≤2 and put τ=λg. If 0<τ≤1/(2N), every interior source in the L reaches the upper target (−τ,2). In particular, g≤1/(4N) works throughout the moving target interval. The bound holds for both the trimmed 20-wall polygon and the full 22-wall polygon. Extending an arm moves existing walls without adding a corner. These are sufficient width bounds. Their optimal values remain open.

## The repeating sequence of squares

Measure lower coordinates inward, left and down from (2,3). Call the shared square C, the horizontal squares H₁ through Hₚ₋₁, and the vertical squares V₁ through Vᵩ₋₁. Follow the [three-square unfolding](doorway-l-chamber.md) backward from the doorway. Each row spans a vertical travel of a. Record the physical square and the two signs of the inward velocity. At an unfolded vertical grid line apply X, crossing into the neighbor or reversing the first sign at a wall. At a horizontal grid line Y does the corresponding operation on the second coordinate. This uses standard mirror unfolding. [Masur and Tabachnikov, sections 1.3 and 1.4](https://math.uchicago.edu/~masur/handbook1.pdf)

Away from a change of strip, one complete row applies X then Y. In the first strip, the states just after each horizontal line follow this order, starting at row one.

1. Visit Vⱼ outward for j=1 through Q−1 with signs ((−1)^(j−1),+). Return down the list with both signs reversed.
2. Visit C with signs (+,−).
3. Visit Hᵢ outward for i=1 through P−1 with signs (+,(−1)^(i−1)). Return down the list with both signs reversed.
4. Visit C with signs (−,+), then repeat.

In the vertical arm each outward row flips the horizontal sign and advances one square vertically. At its tip the vertical sign reverses as well. In the horizontal arm each row on the outward run advances one square horizontally and flips the vertical sign. At its tip both signs reverse. At C the stated signs send the next row into the other arm. This proves the period 2N and gives each square two opposite sign choices.

![The eight-row cycle visits each square twice in either four-square L](doorway-long-arm.png)

Write Aₙ for this state in row n before X. X and Y commute on each Aₙ. To see why, inspect the vertex ahead of the two velocity signs. At a convex corner both moves reflect. At a straight wall one move reflects while the other passes to a neighbor. The only three-square vertex is the reflex corner. Its incoming states C++, H₁−+, and V₁+− never occur among the Aₙ. This proves commutation along the entire sequence.

The row where the ray changes strips omits its vertical grid crossing. Immediately after that row its state is Y(Aₙ). The next X takes it to X(Y(Aₙ))=Y(X(Aₙ))=Aₙ₊₁. Induction gives a useful identity. The state **after X in the second strip** equals the state **before X in the first strip** at the same row index. In the transition row itself the state stays Aₙ until its final horizontal crossing.

## Arrange a crossing for any source

Use backward speed (1−δ,1) in unfolded lower coordinates. Let e denote the entry distance from the left end of the opening, and u=g−e. Choose

    τ/4 < δ < τ/3,    e=4δ−τ,    B=g+τ,    u=B−4δ.

Then 0<e<τ/3≤2g/3. The upper ray has developed abscissa e+v(1−δ) after vertical travel v. At v=1 this lies in (0,1), since 3e<τ. At v=3 it lies in (2,3), since τ≤1/(2N). Thus the three smooth wall hits from the [upper construction](doorway-moving-target.md) persist, in the order right wall, ceiling, left wall. At v=4 the abscissa folds from 4−τ to −τ at height two.

For backward lower travel t write w(t)=δt−u. The unfolded coordinates are (t−w(t),t). The initial crossing of w=0 occurs before the first horizontal grid line since u/δ<4≤a. The ray enters V₁ with both signs positive. The first strip has 0<w<a and the second has a<w<2a.

In any square containing the source, use the sign choices in the row sequence to choose signed local coordinates 0≤rₓ≤rᵧ≤a. Reversing both signs replaces both coordinates by their complements in a, so such a choice always exists. Either square description gives the physical point on an interior seam. Set

    w′=rᵧ−rₓ,    w=a+w′.

Here w′<a, since no square vertex is interior to this one-square-thick L. At travel d=na+rᵧ with the chosen row index, prescribe w(d)=w. The local unfolded abscissa in the second strip after X is rᵧ−w′=rₓ. Its signed physical square is exactly Aₙ. If the transition occurs within the terminal row, that row stays in Aₙ and gives the same coordinates. When w′=0 the ray ends exactly on the dividing diagonal. An interior source there is not a grid vertex.

The allowed d form an arithmetic progression of spacing 2Na. To match the source take δ=(w+B)/(d+4). The available open interval for d has length

    (w+B)(4/τ−3/τ)=(w+B)/τ > 2Na.

The strict inequality holds even at τ=1/(2N) because w≥a and B>0. Its lower endpoint 3(w+B)/τ−4 exceeds 2Na. Thus a positive time with the required row and ordinate always exists. This uses the full range 0<e<τ/3. A narrower entry interval can miss the prescribed row.

## Rule out early entry and remove a corner hit

A return to the physical doorway requires a horizontal grid crossing in C at inward height zero. In the first strip the corresponding state is C−+ at n≡0 modulo 2N. The physical abscissa equals w(t). At the first such positive time, t≥2Na gives w(t)>g since aδ>g and u<g. Subsequent first-strip returns remain farther away.

In the second strip the pre-crossing state for X is Y(Aₙ₋₁). It reaches the doorway height in C only in state C++, following C+−. The other pre-state in C is C−− and sits at inward height a. At a possible return time b the inward abscissa equals 2a−w(b). Since d−b≥rᵧ≥w′, it satisfies

    2a−w(b)=a−w′+δ(d−b) ≥ a−w′+δw′ ≥ aδ > g.

Thus the closed doorway is clear before the source. At the strip transition itself an exact grid vertex cannot be the doorway corner. A state aiming at that corner would have to be C−−, absent from the first-strip sequence.

The only remaining intermediate mesh-vertex contact can occur at c=(a+B)/δ−4, where w=a. If c is a grid time, the incident vertex is the forward vertex of Aₙ₋₁. The commutation argument classifies it as a straight-wall point or a convex corner. At a straight wall the physical ray makes an ordinary reflection. At a convex corner the formal double reflection reverses both velocity signs. It agrees with either ordering of the two moves and retraces the preceding path. If c<d, the source already occurred at time

    2c−d=(2a−w+u)/δ > 0.

This time precedes c. End the backward path there, before the corner, and reverse it to launch from the source. No illegal reflection remains. The construction always yields the required first doorway crossing.

## Checks and scope

The [exact checker](doorway-long-arm.py) compares the symbolic row sequence with the edge permutations in the tested shapes. It then replays the prescribed path against the maximal physical walls, testing the target, each corner encounter, and the first crossing. For (P,Q)=(3,2) and (2,3), 68 inputs give 136 physical replays across the two wall counts. They cover the original width range, the inclusive bound g=1/16, the λ=1 endpoint g=1/8, and both exact vertex cases. Ten inputs in five other arm configurations supply 20 further replays. All 156 pass. The argument for arbitrary P and Q comes from the symbolic period and clearance inequalities.

The common tile size can vary continuously. The lengths of the arms in units of that tile size are integral. The proof covers the stated upper target interval. The unrestricted one-cut and 20-wall conjectures remain open. The proof awaits independent review.
