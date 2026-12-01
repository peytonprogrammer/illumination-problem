Advances: T10, fixed-path reductions for the 36 open marked charts on 8052 and the stacked hall.

**Prediction before checking.** Zero of 36 charts reduce to finitely many rooms by the recorded paths. **Result: zero.** One 8052 terminal witness removes three wall dimensions simultaneously on its domain. One extremal interface position tests a floor-return construction for every passage split in each hall chart.

## What transfers

Fix the marks in physical coordinates. A regular polygonal path transfers if its open legs remain in the room and its reflection points remain on smooth walls with the same normal. These conditions follow directly from the reflection law. A moved lip can open a previously solid bounce point. A shrinking wall can also cross a leg that never touched its original position.

For a whole parameter interval, the conditions must hold throughout the interval. An outward extension beyond the entire path is one sufficient case. In 5964 the path uses x≤9, both marks stay fixed, and only the bottom chamber's far wall moves. This proves the width family using one chord. [5964 width theorem](mask5964-return-growth.md)

The ledger uses independent coordinates after translation. “All” below means every integer value preserving the chart, with the other independent coordinates fixed. “Conditional” identifies the winding or clearance test for a fixed witness. “Endpoint moves” precludes replaying that same chord, even after a common translation. Existence of another avoiding chord remains open wherever the recorded tests give none.

## 8052 first

Put the passage between x=0 and x=C, with floor zero and roof H. The horizontal parameters are **l, B, C, A, w, b**. The terminal widths are l,w, the marks have abscissas −B,C+A, and the appendage has width b. Thus l>B>0 and w>A>0. The vertical parameters are **q, β, d, H, P, z**. The marks have heights z,−β, the bottom lies at −q, the appendage opens above d, and the left roof lies at P.

| Source and target ranks | Independent dimensions | Height order and applicability |
|---|---:|---|
| (1,5) and (5,1) | All 12 | 0<d<z<H<P. Either connector entry sign can occur. |
| (1,6) and (5,1) | 11, omit z and set z=H | 0<d<H<P. Moving H moves S. |
| (1,7) and (5,1) | All 12 | 0<d<H<z<P. The connector entry descends. |

In all three rows 0<β<q. The following decisions use the terminal images U,V from criterion (1), a strict-entry witness with slope magnitude p and mouth heights e,f. [Image and clearance equations](single-return-criterion.md)

| Free coordinate | Can the recorded chord avoid the change? |
|---|---|
| b, P, q | **All three at once whenever (1) passes.** No leg enters the appendage. The left leg stays between e and z, below P. The right leg stays between −β and f, above −q. The reflected parts of the side walls remain solid. |
| l | **All l>B if U=B.** The left leg stops at S before its first far-wall contact. Every other positive image visits the moving wall. |
| w | **All w>A if V=A.** Every other positive image visits x=C+w. Moving the appendage together with that wall does not preserve such a bounce. |
| d | **Conditional.** If V=A, every legal d works. Otherwise require d>f−wp. Later contacts on that wall occur lower. This covers the full positive lattice range whenever its smallest legal d passes. |
| H, with z fixed | **Conditional.** A descending connector with j=0 clears the roof for H>max(e,f). If U>2l, it also needs H<e+2lp at the first left mouth return. Intersect with the chart's height order. A positive full connector winding, or a rising entry followed by descending exit, reflects on the moving roof. |
| B, C, A | **Endpoint moves.** Each changes the horizontal separation B+C+A when varied alone. |
| β, z, or H when z=H | **Endpoint moves.** Each changes the vertical separation z+β. |

Two useful qualifications follow from the existing bounds.

- For d<z≤H and β≥z the rounded branch has U=B, j=0 and 0<f<wp. It removes l,b,P,q and admits every legal d. Below the shoulder it also works throughout H>z at fixed z,P. At the shoulder changing H changes the endpoint. [Rounding without a cutoff](terminal-return-lemma.md)
- For z≥H and dC/H≥abs(w−2A), the winding theorem supplies a witness, so b,P,q can be suppressed together. Its construction can use either far wall. Centering A=w/2 does not permit varying w at fixed A while retaining centering. The earlier direct-bottom vertical comparison with w(1+β/z)>2max(A,w−A) also avoids the bottom floor and left roof. Its version using travel 2q−β may reflect on the moving floor. [Winding theorem](single-return-criterion.md) · [Vertical comparison](orthoconvex-8052-short-winding.md)

For the terminal test, one can therefore set b=1, q=β+1 and P=max(z,H)+1 simultaneously. To cover all appendage lip heights with one seed, test d=1 whenever that rank is realizable. A passing seed there clears every higher legal lip. For z≥H the band also covers the whole tail C≥H abs(w−2A)/d. That result chooses windings again as T moves; its cutoff depends on the other free dimensions.

For example, the recorded centered 8052 witness has p=29/48, e=166/48 and f=108/48. It visits both far walls. At the fixed marks z=24, β=5 it works simultaneously for P≥25, q≥6, b≥1, 4≤H≤8 and 1≤d<H. Indeed H must lie between 166/48 and (166+8·29)/48, while f−8p<0. This uses the stored witness for the whole stated range. [Centered replay](single-return-criterion.md)

The equal-shoulder placement satisfying obstruction (4) excludes the whole terminal branch. Its recorded repair reflects at the far end of the appendage. That ray uses b. The obstruction does not exclude all appendage-avoiding paths. In every row C and both marked mouth offsets still vary. [Equal-shoulder obstruction and repair](single-return-criterion.md)

## Stacked hall

Use the common-floor frame for the five masks. Transpose 1631 and 3679. The **six horizontal dimensions in every chart** are l,B,C,c,A,w with marks at −B,C+A. The terminal widths are l,w. The two middle widths are c and C−c, with 1≤c≤C−1. This basis separates changing the total passage length from moving only its internal step.

The vertical dimensions are the distinct positive support heights Y₁<…<Yₖ and the free heights a,b of the left and right marks. Here b denotes a mark height. Use Y₀=0. Height rank 2i means exactly Yᵢ, so omit that independent mark coordinate. Rank 2i+1 means a free integer strictly between Yᵢ and Yᵢ₊₁. Marks within the same gap need no fixed ordering.

The table lists every chart. Within each row take every listed rank independently. The profile gives the support index of each column roof from left to right. Repeated indices denote one moving support. This table and the coordinate tests below specify every dimension of every rank pair.

| Mask | Vertical ranks (left a, right b) in the common-floor frame | k | Roof profile | Charts | Extremal split c |
|---|---|---:|---|---:|---|
| 1631 | (5,1), (5,2), (5,3) | 3 | 3,2,1,2 | 3 | 1 |
| 3679 | (5,j), j=1,2,3,4,5 | 3 | 3,2,1,3 | 5 | 1 |
| 6623 | (i,5), i=1,2,3,4,5,6,7 | 4 | 4,1,2,3 | 7 | C−1 |
| 6591 | (i,j), i=5,6,7 and j=1,2,3,4,5 | 4 | 4,2,1,3 | 15 | 1 |
| 5055 | (7,j), j=1,2,3 | 4 | 4,3,1,2 | 3 | 1 |

Each chart has 6+k plus one independent dimension per odd height rank. For example, 6591 at (6,4) has ten: a=Y₃ and b=Y₂ are pinned. At (5,3) it has twelve. The existing ledger gives the corresponding original ranks and transpositions. [D169 rank mapping](return-coverage-ledger.md)

**Wall decisions for all 33 charts.** Let h₁,h₂ be the two middle roof heights from the profile. A passing floor-pivot witness has mouth images U,V, slope p=(a+b)/(U+C+V), and pivot ξ=a/p−U in (0,C). Its passage graph is y=p abs(x−ξ). [Common-floor criterion (2)](single-return-criterion.md)

| Free coordinate or support role | Fixed-path decision |
|---|---|
| l and w | **All** l>B when U=B, and all w>A when V=A. Otherwise the leg in question hits its far wall. |
| B, C, A | **Endpoint moves.** The marked horizontal separation changes. |
| c at fixed C | **Conditional, one extremal test.** The two mouth tests stay fixed. The step test is p abs(c−ξ)<min(h₁,h₂). A witness passing at the table's extremal split passes for every split. |
| Yᵢ used only by terminal roofs | **All** chart values at fixed marks. Each terminal leg stays below its own roof because both its mark and its entry do. This includes a support shared by both terminal caps. |
| Yᵢ used by middle roof hⱼ | **Conditional.** Its exact lower bound is the larger endpoint height of the graph on that column. If j=1 and U>2l, also require Yᵢ<pξ+2lp. If j=2 and V>2w, require Yᵢ<p(C−ξ)+2wp. Intersect with all roles of the same support and its rank range. The entire lattice range works precisely when all its values pass these bounds for the witness. |
| a or b free, or Yᵢ carrying either mark | **Endpoint moves.** This overrides any cap or roof entry. No listed chart pins both marks to the same support. |

For the extremal split, give the lower roof its longest possible column. The physical graph already clears that entire column. Shortening it replaces part of its roof by the higher one. The graph stays strictly below the step and never reflects there. Both mouth lips and all terminal reflections remain fixed. Thus, **for the floor-pivot construction**, finding a witness for the extremal split is necessary and sufficient for covering every split at those other parameters. If the extremal split fails, shorter splits may still pass.

The stored off-center 6623 witness gives one simultaneous check. Its widths are (5,2,1,3), C=3, p=7/9, ξ=1 and a=b=7. Its split c=2 is already extremal. The low and high roofs need heights greater than 7/9 and 14/9 respectively. Only the right lip has an upper bound, 56/9. Thus this same chord works for both integer splits, every 1≤Y₁<Y₂<7, and every 7<Y₃<Y₄. That removes all four support heights and the split at these fixed marked offsets and widths. [Stored off-center winding](terminal-return-lemma.md)

The 6623 width-two theorem supplies a floor seed at (l,c,C−c,w)=(2,1,1,2), h₁=1, h₂=2. It allows arbitrary ranked terminal caps above the fixed marks. If a mark moves, the theorem reaches it by truncating the reflected ray at a different time. In the unequal-width re-entry example the right ray instead folds across two columns. Testing the old terminal image misses this path. D162 also permits unrestricted growth of attachment roofs at fixed marks wherever its seed reflects only inside the base hall and the added area preserves those contacts. Its aspect-ratio hypothesis still governs seed existence. [6623 theorem](mask6623-floor-return.md) · [Re-entry example](single-return-criterion.md) · [D162](../d162-review-combs/review.md)

## Decision

The extremal split removes one *interior* shape choice from the floor-pivot proof obligation on every hall chart. Outer dimensions disappear together wherever a confined seed exists. The remaining data still include the mark-to-mouth distances and the total passage width. Even after horizontal rescaling, their ratios are free. None of the recorded winding rules covers those ratios on a whole listed chart. Different seeds that avoid different walls separately do not establish a seed that survives all changes. The result is **0/3 on 8052 and 0/33 on stacked hall reduced to finitely many named rooms**. Existence of other confined itineraries remains open. No searches or replays were used.
