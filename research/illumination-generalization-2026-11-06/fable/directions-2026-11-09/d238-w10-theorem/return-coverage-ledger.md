Advances: T10, coverage ledger for mask 8052 and stacked hall LLLLLLRLRR, 2026-12-01.

**Decision.** Stop both closure attempts here. Three marked charts remain on 8052 and 33 remain on the stacked hall. The results below cover parts of those charts. None supplies every lattice placement in a remaining chart.

**Prediction before counting.** I expected eight grouped entries: three 8052 placements and five hall masks. On a common counting unit that is **36 marked charts across six masks**. A marked chart fixes the mask and the two doubled ranks. Odd ranks denote open gaps. Even ranks denote supporting lines. Gap lengths and mark offsets inside open gaps remain free. The tables give the exact chart list for these two scopes. An open row means the all-length theorem remains outstanding. [D169 recorded counts, §3](../d169-review-d15r3/checks.log)

## Mask 8052

D169 covers every pair of ranks on this mask except the three below. All three have the same target rank (5,1). In the full orthoconvex word, d169 originally left 21 marked charts across nine masks. This ledger concerns 8052 only.

Use the passage floor as height zero. Its roof is H, the appendage opens above d, the source has height z, and the target has height −β. The bottom floor has height −q. Write C for the passage width, w for the right terminal width, and A for the target's inward distance from its mouth. Thus 0<d<H, 0<β<q and 0<A<w.

| Source rank | Checked height range | What the return results prove | What still needs all-length coverage |
|---|---|---|---|
| (1,5) | d<z<H | β≥z gives the rounded terminal image. The exact criterion admits either rising or descending connector entry. | β<z outside the earlier comparisons, compact core and successful winding tests. |
| (1,6) | z=H | Both β≥z and the band dC/H≥abs(w−2A) suffice independently. Only descending entry is possible for the straight terminal legs. | β<z and abs(w−2A)>dC/H outside the other certificates. The equal-shoulder miss in (4) defeats the terminal test. Its named room is already lit through the appendage. |
| (1,7) | H<z<P, with P the left roof height | The band dC/H≥abs(w−2A) suffices. The paired-winding bound applies when both rounded slope endpoints clear each gate and applicable wall. It covers the recorded frontier for m≥1000. | Off-band placements left by the paired-winding, earlier comparison and local boundary certificates. No theorem selects a passing itinerary throughout this row. |

The terminal lemma requires one legal connector traversal plus clearance at each earlier terminal side contact. The single-return criterion expresses those conditions for the listed signs, using the same winding denominator at both mouths. A positive test covers its tuple. The existence of an integer winding satisfying it is an additional hypothesis. [Terminal-return lemma](terminal-return-lemma.md) · [Single-return criterion (1), winding rule and obstruction (4)](single-return-criterion.md)

**Earlier coverage applies cumulatively to all three rows.** In particular, put t=2q−β. The vertical comparison covers w(1+t/z)>2 max(A,w−A). At A=w/2, its right side equals w and t/z>0. Consequently the centered target was already covered at every size in all three rows. The newer proof gives a different chord and the explicit off-center band at z≥H. No doubled rank fixes A at the center. [Short-winding comparison (2)](orthoconvex-8052-short-winding.md)

The earlier vertical and horizontal gate tests remain available, as do the fixed-itinerary wall returns. The compact certificate covers all three rows when each refined gap is at least 1/12 of its axis span. D269 covers its specified above-shoulder neighborhood. D271 covers intact-room boundary neighborhoods under its stated hypotheses. None of these conditions follows from a rank pair. The linked cover table gives the other metric tests and their domains. Subtract their successful regions, the recorded lit families and individual witnesses when interpreting each remainder. [Gate tests](orthoconvex-8052.md) · [Wall returns](orthoconvex-8052-wall-return.md) · [Metric cover table](8052-compact/cover-table.md) · [D271 scope](8052-compact/mechanism-audit.md)

## Stacked hall LLLLLLRLRR

D169 certifies 1,042 of 1,075 marked charts for this word. The five rows below list the other 33 without duplication. Pairs are unordered. Heights and widths in the profile column use the original increasing support levels. For the first two rows, exchanging the axes turns their common left wall into the floor. In every row the marks then lie in opposite terminal strips. [D169 §3](../d169-review-d15r3/checks.log) · [Stacked-hall rank ledger](stacked-hall-certificate.md)

| Mask | All remaining rank pairs | Count | Column heights above the common floor | Metric coverage |
|---|---|---:|---|---|
| 1631 | (i,7) with (5,1), i=1…3 | 3 | x₃,x₂,x₁,x₂ after exchanging axes | Hall bound or floor-pivot test in the exchanged axes. The two middle roofs have heights x₂ and x₁. |
| 3679 | (i,7) with (5,1), i=1…5 | 5 | x₃,x₂,x₁,x₃ after exchanging axes | Same tests. The terminal roofs have equal height, but their widths and mark offsets remain free. |
| 6623 | (1,j) with (7,5), j=1…7 | 7 | y₄,y₁,y₂,y₃ | Hall bound or floor-pivot test. The specified width-two family below covers all seven ranks in that family. |
| 6591 | (1,i) with (7,j), i=5…7, j=1…5 | 15 | y₄,y₂,y₁,y₃ | Hall bound or floor-pivot test with the higher middle roof first. |
| 5055 | (1,7) with (7,j), j=1…3 | 3 | y₄,y₃,y₁,y₂ | Hall bound or floor-pivot test with the source-side lip at y₃. |

**Hall bound.** Each profile has a solid floor and nested upper intervals above its lowest roof. D162 covers every mark pair if every added rectangle satisfies 8Ah≤cu. Here A is the full hall width, c its base height, u the attachment width, and h its top height above c. Nesting holds in all five profiles. D169's ranks do not constrain this aspect ratio. [D162, §2](../d162-review-combs/review.md)

**Floor-pivot test.** For all five profiles, the two middle columns have a common floor and positive roofs. The far terminal walls are solid. Criterion (2) requires admissible mark images, a pivot strictly between the mouths, clearance at both ends of each middle column, and both applicable mouth-wall returns above their lips. The gcd test (3) checks only the pivot. A paired-winding certificate supplies the required images when its two endpoint slopes pass all those inequalities. These statements apply in the axes indicated in the table. [Common-floor terminal lemma](terminal-return-lemma.md) · [Exact floor and lip tests](single-return-criterion.md)

**6623 family.** The unconditional floor-return theorem assumes column widths (2,1,1,2) and heights (P,1,2,Q), with integral P>Q>2. The open terminal columns then each contain one integer abscissa, their center. The proof reaches every allowable integer mark height there. D169 covers the other placements, so this family is fully lit. The named unequal-width example satisfies the floor-pivot test for its specific pair. Conversely, the equal-height (1,5) with (7,5) example requires mouth re-entry for the recorded floor chord. Both named pairs are lit. [6623 family theorem](mask6623-floor-return.md) · [Unequal-width example](terminal-return-lemma.md) · [Re-entry example](single-return-criterion.md)

For each hall row, the all-length obligation remains outside the hall bound and successful floor-return certificates, after removing the known lit instances. For 6623 also remove the entire width-two family above. The tables count open chart names. They do not count metric failures, dark pairs, or placements needing two returns.

## Closure decision

The chart list is finite. Each open chart permits arbitrarily large gap lengths, and the record supplies no cutoff reducing its remaining obligation to finitely many rooms. In both scopes a known lit chord leaves the terminal itinerary used by the winding criterion. More replays of that itinerary cannot establish its universal success. Neither scope qualifies for a closure review. This ledger uses only stored results.
