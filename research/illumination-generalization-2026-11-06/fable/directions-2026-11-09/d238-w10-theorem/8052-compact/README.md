Advances: T10, mask 8052, degeneration and compact-interior certificates.

The finite calculation covers all three real source placements when each normalized refined gap is at least 1/12. The boundary-neighborhood lemma remains open.

## The recorded frontier

The [recorded short-winding frontier](../orthoconvex-8052-short-winding.md#frontier) defeats two sufficient winding estimates. The horizontal identity below lights that sequence eventually. Its full boundary neighborhood remains open.

Normalize each bounding span to one, including mark levels when taking consecutive differences. Independent axial scalings preserve every unfolded itinerary. Use the notation of the frontier, with ε=1/100 and X=4799·17. In the above-shoulder chart the normalized refined gaps, left to right and bottom to top, are

    (12−B, B, 1, A, 4−A, X−17)/X,
    (ε, 8m−2ε, 1/1200, 4−1/1200, 12m−4, ε)/(20m).

Here B=8(12m+ε)/(8m+4−ε) and A=12(8m+4−ε)/(159(12m+ε)). Thus B→12 and A→8/159. The vertical gap vector tends to (0,2/5,0,0,3/5,0). The first horizontal gap also vanishes. In the product of closed simplices this face has five vanishing coordinates.

Keep horizontal coordinates in units of 1/X. Above level 2/5 the surviving rectangle spans [0,12]. Below it the surviving rectangle spans [13,17]. The connector [12,13] collapses to a **positive-length segment** on that level. The right extension [17,X] also flattens onto the level. Keep its two banks and its attachment at 17. The source tends to the upper-left convex corner (0,1). The target tends to a smooth floor point with horizontal coordinate (13+8/159)/X. Thus the boundary type combines a narrowing passage, a disappearing appendage and two moving marks. It involves one separating passage. [Compactness induction](../../../../../qclass-closure/bbbb/compactness-induction.md#boundary-data-and-lower-wall-problems)

## Required neighborhood lemma (open)

Let b be the two normalized vectors at this limit. There exists η>0 such that every valid marked 8052 configuration at sup-norm distance less than η from b has a legal chord. Include perturbations of every surviving dimension and arbitrary relative rates among the five small coordinates. This statement implies eventual lighting of the recorded frontier. A proof on that sequence alone would establish less.

The matching equation from first-hit gluing applies after sealing the separating strip at its two mouths. A crossing at slope s needs the same signed height at both mouths after adding Cs modulo 2H. The right chamber includes the extension. A construction inside its rectangular part must check that every proposed reflection at the attachment hits surviving wall. The passage length is one against chamber depths 12 and four in the same horizontal units. The rectangular sufficient condition requires length greater than four times the larger depth. Even after deleting the appendage, this condition fails. [First-hit gluing](../../../../../qclass-closure/bbbb/resonant-gluing.md)

The moving-wall and resonant-return lemmas supply prescribed legs through one shared doorway, subject to their chamber, target or limiting-direction hypotheses. They do not match a positive-length passage between these two moving endpoints. The perpendicular-passage result treats two consecutive crossings at right angles and proves coverage on specified width families. D265 specializes field-eligible darkness inside a stratum. It supplies no uniform neighborhood on this boundary. [Moving wall](../../../../../qclass-closure/bbbb/doorway-moving-wall.md) · [Resonant return](../../../../../qclass-closure/bbbb/doorway-resonant-return.md) · [Perpendicular passages](../../../../../qclass-closure/bbbb/perpendicular-passage-rounding.md) · [D265 review](../../d265-review-compactness/review.md)

## Compact calculation

For each of the three source placements, let K(d) consist of all normalized refined positive gaps at least 1/d on both axes. Positive gaps on each axis sum to one. The equality placement records the source and upper shoulder as one level. The finite union of these three closed products of simplices is compact. The initial choice was d=12. The complement includes approaches to other faces as well as the recorded frontier. No proved collection of boundary neighborhoods covers that complement. Openness gives a finite subcover only after lighting has been established at every point.

The generator now supports one or more specified terminal side reflections. It identifies the full target column and derives both side walls from occupied neighboring cells. For j side contacts, terminal width W and target depth A, unfolded terminal travel is 2⌈j/2⌉W+(−1)ʲA. At contact i, use the unfolded transverse ordinate at travel Dentry+iW. Require it strictly inside one signed periodic image of a solid wall interval. Every interval endpoint and the endpoint displacement are linear in the appropriate axial gaps. Multiplying by total travel gives strict bilinear margins, including at the first far wall and at every return mouth. The compact run offered one-pass paths and one or two contacts at either end. [Generator](../../d262-proof-generator/gen.py) · [Physical-wall replays](replay.py)

For k gaps on an axis, the vertices of the unnormalized K(d) simplex are the all-ones vector plus d−k in one coordinate. Divide by d to recover normalized gaps. A bilinear margin on the product equals its vertex-pair values weighted by products of the two barycentric vectors. The solver allows **any** nonnegative weights summing to one. UNSAT of the simultaneous miss therefore proves coverage of all real gap vectors in the stated core. All vertices and coefficients are rational. A feasible relaxed weight matrix need not correspond to a room. [Barycentric generator](barycentric.py)

## A partial degeneration lemma

Near the face, a necessary vertical resonance for darkness is dX/(e x₃) integral. Here X is the full width, d=y₂−y₁ and e=y₃−y₂. To see this, put r=dX/(e x₃) and δ=|r−1|. The limiting face does not determine the rate d/e. The following argument initially concerns the sector where 0<δ<1/2 and x₂/x₃>1/2. Choose j nearest 1/(2δ). Then 2jr lies within δ of an odd integer. Choosing the vertical gate image k to cancel that odd integer satisfies the strict [vertical center test](../orthoconvex-8052.md). In unrestricted approaches to the same face, d/e can have any positive limit or diverge. More generally, x₂/x₃>1/2 alone makes that argument work for **every nonintegral r**: use δ=dist(r,ℤ), with 0<δ≤1/2. At integer r, sufficiently large d/e still gives the zero-winding center test. The integer resonances beyond one cannot be discarded from a full neighborhood without a separate bound.

A horizontal identity gives a second result. In units measured upward from y₁, let P and R be the left and right chamber heights. Let A,B be the positive horizontal target-to-mouth and source-to-mouth distances. Let C be passage length, H passage height and D=A+B+C. Choose source and target images V and Z. The images can translate independently by 2P and 2R. Both initial vertical signs and both terminal image signs are available.

Use gate representatives −H<E<H and 0<F<2H. The first crossing shares the floor. The second shares the roof. The unfolded equations are

    E=V+Bλ,     F=E+Cλ−2Hi,     Z=F+Aλ.

Consequently AE+BF=AV+BZ for every integer middle winding i. Increasing i by one increases E by 2HB/D and decreases F by 2HA/D. Shrink the first interval by HB/D at each end, and the second by HA/D. The line intersects the interior of this smaller rectangle whenever

    |AV+B(Z−H)| < H(A+B−2AB/D).                               (1)

Choose a point in that intersection and round its real i to the nearest integer. Both crossings are strict, and the endpoint equation holds exactly. This is a horizontal one-pass chord. The fourth column is never visited. One consequence for any integers j,k is

    0 < |jAP+kBR| < H(A+B−2AB/D)  ⇒  lighting.                 (2)

Indeed, round the number of translations by (2jP,2kR) to minimize the absolute left side of (1). This supplies a winding for every initial offset.

**The recorded frontier is lit for every real m≥1000.** Here AP=12R/159 and BR=8P, so BR−159AP=−47.8 exactly. Also B=12−47.8/R>11.994, 0.05<A<0.0505, and B/D<12/13. Thus 4(A+B−2AB/D)>4(11.994+0.05−24·0.0505/13)>47.8. Apply (2) with (j,k)=(−159,1). This proves eventual lighting along the previously recorded sequence, and on the open set satisfying its strict inequality. It leaves the earlier winding estimates and their counterexamples intact.

A neighborhood proof still needs the simultaneous integer vertical resonance and commensurate horizontal periods. Indeed, if AP/BR is irrational the translation group in (1) is dense. If AP/BR=p/q in lowest terms, a miss requires its spacing parameter g=AP/p=BR/q to satisfy g≥H(A+B−2AB/D). The face does not bound p or q as H approaches zero.

## Finite reduction on the 1/12 core

For the below-shoulder and equal-height placements the generator tests fixed words directly. The above-shoulder proof uses the vertical gate test, the horizontal identity (1), and a second launch from the same mark.

**Vertical resonance.** Set X=1 and write l=x₁, C=x₂−l, w=x₃−x₂ and r=d/(e x₃). The vertical gate test works whenever |2jr−(2k+1)|<u for some integers j,k, where

    u=x₂/x₃ + (d/e)(C+w)/x₃.

Here d/e≥1/7, x₂≥1/4, x₃≤11/12 and l≤x₂. Thus u≥1/7+6x₂/(7x₃)≥29/77>1/3. For any noninteger r put δ=dist(r,ℤ). For 0<δ≤1/3 round j to the nearest integer to 1/(2δ). Then 2jr lies within δ of an odd integer. For δ>1/3 choose j=1. The error is then at most 1/3. This gives a chord in both cases.

If j=k=0 fails, d(C+w)≤ew. Hence r≤w/((C+w)x₃). For x₃≥1/2 this is strictly below two. Otherwise w≤1/4, C≥1/12 and x₃≥5/12, giving r≤9/5. A dark configuration on this compact chart must therefore satisfy **r=1**.

**Second launch.** Use (1) first with B and then with B′=B+2x_S. The latter launches toward x=0 and reflects once from the solid left wall before reaching the gate. If it hits a convex corner there, its formal continuation retraces the incoming segment to S. Launch from that later S to obtain the legal suffix. No other vertical side occurs before the first gate.

For a miss of both launches write AP/(BR)=p/q and AP/(B′R)=h/k in lowest terms. Irrational ratios give a dense set of offsets in (1). The first launch requires g=AP/p=BR/q≥5H(A+B)/9. Indeed C/(A+B+C)≥1/9 and 2AB≤(A+B)²/2. The second requires g′=AP/h=B′R/k≥H(A+B′)/2. Since P+R=1+H and H≥1/6, Cauchy–Schwarz gives

    (√p+√q)² ≤ (P/H+R/H)(pH/P+qH/R) ≤ 63/5,
    (√h+√k)² ≤ 14.

These finite ranges include every possible miss, including equality in the radius bounds. The two exact ratios also give B′/B=kp/(hq)>1. Intersecting that linear equality with the horizontal 1/12 simplex leaves **94** nonempty index cases. The vertices of the slice are its original vertices on the plane plus its original edges' intersections with the plane. Take their products with the vertical simplex vertices as before.

**Offset exclusions.** Let ρ=y₄−y_S and τ=y_T−y₀. Modulo 2g, the offsets in (1) include (p+q)g±Aρ±Bτ. To verify this, reflect the source image around the roof and the target image around the floor, then translate by their full periods. After the choice of signs the translations still give all multiples of 2g by Bézout. For each z≡p+q (mod 2) with |z|≤p+q, a miss therefore requires

    |p(Aρ±Bτ)+z AP| ≥ (5p/9)H(A+B).

Use the analogous test for (h,k,B′) with factor 1/2. The generator can discard any case that also passes the [vertical floor-image span test](../orthoconvex-8052-short-winding.md#vertical-comparison-with-free-horizontal-gaps). The remaining cuts express consequences of the two ratio equalities. Examples include

    (x₃−tX)(d−te) ≥ 0,        (qA−tpB)(R−tP) ≥ 0.

Each factor pair has the same sign for every real t. The checker uses a finite list of rational t. At countermodels it adds a fixed path only when all its strict margins hold there. UNSAT of the resulting linear system then excludes an actual miss. The scope is the closed K(12) core, including ties in its lower bounds. The constructive rounding tests handle nonresonant inputs. The above-shoulder proof is a finite arithmetic certificate; its nonresonant part uses parameter-dependent windings.

## Result and reproduction

**Compact theorem (unreviewed).** Every real 8052 configuration in K(12) lights its specified pair, in all three placements. Below the shoulder, 20 fixed witnesses suffice. At the shoulder, 15 suffice. Above it, the two launch tests and the vertical gate test leave 94 finite resonance slices. Ninety slices close with the analytic inequalities. Four also use fixed paths selected by CEGAR. Both solvers return UNSAT on every slice. This does not cover configurations with a refined normalized gap below 1/12.

- [Below-shoulder certificate](below-12-bary.smt2) and [witnesses](below-12-bary.json)
- [At-shoulder certificate](equal-12-bary.smt2) and [witnesses](equal-12-bary.json)
- [Above-shoulder certificates, one SMT-LIB file per slice](above-12-certificates.zip) and [selected paths](selected-paths.json)
- [Generator log](certify.log) and [fixed-manifest replay](certified-replay.log)

Run the following from this directory with the project solver environment:

    /tmp/illum-smt/bin/python replay.py
    /tmp/illum-smt/bin/python second_launch.py --replay

The first command traces nine CEGAR witnesses against physical walls. It includes both terminal ends and both reflection counts. It also checks the frontier formula at m=1000 with exact rational gate arithmetic. The second command regenerates and checks the 94 above-shoulder cases from the fixed manifest. The final dual checks allow six seconds per solver call. For the other two placements, read either SMT-LIB certificate directly with Z3 and cvc5. The following commands rebuild them from their fixed path lists:

    /tmp/illum-smt/bin/python -c "from discharge import *; assert discharge('below',12,'',8,here/'below-12-bary.json') == ('unsat','unsat')"
    /tmp/illum-smt/bin/python -c "from discharge import *; assert discharge('equal',12,'',8,here/'equal-12-bary.json') == ('unsat','unsat')"

Completed stage logs record 584 CPU-seconds across discovery, failed solver queries and certificate replays. Including export retries and validation, the run used about 10.5 CPU-minutes of the 20-minute budget.

The ordinary d262 nonlinear oracle timed out on all three placements. The barycentric relaxation certified the two lower placements directly. On the upper placement, adding the products implied by the ratio equalities eliminated the remaining relaxed countermodels. A feasible relaxed model does not establish a dark configuration.

**First open implication.** A whole relative neighborhood of the recorded passage collapse must light its marked pair, even when the closing gaps have independent rates. The rule covers the original sequence eventually and all sufficiently close configurations with noninteger vertical ratio. It leaves simultaneous exact resonances with horizontal periods large relative to the shrinking aperture. Other boundary faces also remain outside this compact certificate. No closure claim for mask 8052.
