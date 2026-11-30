Advances: T10, Ferrers staircase LLLLLRLRLR.

**Route choice and prediction.** Choose Ferrers: d169 leaves one of 322 position-type pairs on its sole mask, 4991, versus 21 residual pairs for the next-smallest open word. The pair runs from the open top cell to the open bottom-right cell. I give the rounding-plus-certificate method a 60% chance of closing this word. The first test is whether retaining the whole admissible gate interval covers the two-parameter family left by d174 on both axes' previous sufficient tests. Stop this route if the combined rounding tests still leave an unbounded region with no bound on the required residual witnesses, or if an exact example defeats both one-pass lists. No room, parameter or direction search. [d169 coverage](../d169-review-d15r3/review.md) and [d174 residual](../d174-review-deepterm/review.md).

### First symbolic test

**Claim.** The residual pair is lit whenever the four row widths are 2,3,5,W and the respective heights are c,1,1,3, for arbitrary positive lattice dimensions c and W>5. This includes V1 and every member of d174's family W=90m, c=40n−5. V2 as specified has top width 1, so its open top cell contains no interior lattice mark. This observation about V2 does not cover its arbitrary dilations.

**Proof.** Use widths w,u,v,W and heights c,d,e,h in descending order. The source is a units above the first gate at abscissa x. The target is b units below the last gate at abscissa z. Put l=e+b, L=d+l, D=a+L, α=l/L and β=b/l. Develop from a source image s=±x+2wk toward z+2ui+2vj. After subtracting the two middle periods in order, the signed gate coordinates satisfy

    E=(Ls+a(z+2ui+2vj))/D,
    F=αE+R,    R=(d(z+2vj)−2ui l)/L,
    G=βF+(ez−2vbj)/l.

The sufficient windows are |E|<w, |F|<u and |G|<v. At every joint both adjacent folds equal absolute value inside that window. A zero crossing contacts the common smooth left wall. The strict upper ends exclude the reflex corners. The last translated segment reaches the actual target z. [Reviewed Ferrers unfolding](../d170-review-ferrers2/review.md)

Choose j to make G at F=0 nearest zero, with error at most vβ. Pull the third window back to F and intersect it with (−u,u). The length J of that intersection is at least min(2u,u+ve/b): the nearer side extends at least ve/b from zero and the farther side at least v/β>u. Choose i to put R nearest the interval midpoint. Its error is at most uα. Pull this interval back to E and intersect with (−w,w). Comparing radii and midpoint separation gives a length of at least

    min(2w, J/α, w+J/(2α)−u)

when this bound is positive. For (w,u,v)=(2,3,5) the lattice depths are b=1,2. Hence α≤3/4 and J≥11/2. The E interval has length at least 8/3. The sole lattice source abscissa is x=1; together its signed images ±1+4k give every odd integer. Their E-spacing is 2L/D<2. Some source image therefore lies strictly inside the allowable E interval for every permitted a and z.

For instance, in V1 take S=(1,6), T=(7,1), and i=j=0. The source image −1 gives signed gates 3/5, 11/5 and 19/5. Each lies strictly inside its window. The proof covers the whole family independently of this control.

**Still open.** Arbitrary widths and intermediate heights on mask 4991. The spacing improvement uses the midpoint source; an arbitrary source can approach a side wall, making the largest gap between its signed images approach 2w. The full-word prediction remains a judgment.
