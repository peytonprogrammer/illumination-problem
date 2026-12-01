Advances: T10, mask 8052. Seven incidence tests classify boundary labels. The most frequent test is contact of a mark with the physical boundary. The four target images do not provide a uniform lighting lemma for it.

## Classification without enumeration

Use the three gap orders and the definitions in the [cover table](cover-table.md). A distance between two ordered coordinate levels vanishes exactly when the label sets every intervening gap to zero. Apply the following seven tests to any label, including the UNCOVERED portions. The tests preserve the original edges and corners when several of them acquire the same limiting coordinates.

| Tag | Test on the zero gaps |
|---|---|
| M. A mark reaches the physical boundary | Either mark lies on a limiting original closed boundary segment. For a vertical edge, test equality of abscissas and membership in its closed ordinate interval. Exchange axes for a horizontal edge. |
| G. An interior mark aligns with a wall level | A mark outside the limiting boundary newly shares an x or y coordinate with a wall. Ignore ties already present in the positive placement. |
| T. A terminal protrusion collapses | At least one of the upper-left and lower-right protrusions loses width or height. Equivalently, at least one of l, y₄−y₃, w, y₁−y₀ vanishes. |
| L. The connector shortens to zero | C=x₂−x₁ vanishes. |
| H. The connector pinches transversely | H=y₃−y₁ vanishes. Keep L as a separate tag even at H=0. |
| E. The right extension disappears | Its width x₄−x₃ or height y₃−y₂ vanishes. |
| D. The two lower shoulders align | d=y₂−y₁ vanishes. |

These are incidence mechanisms. They need not be independent proof obligations. For example, H implies both D and E. The list is exhaustive: the last five tests detect every original wall gap that vanishes. With all original wall gaps positive, a new zero refined gap puts a mark on a wall level. M or G then applies. More generally, a label combines mechanisms exactly when it satisfies multiple rows. This rule also covers intersections of arbitrary codimension. The interior has no degeneration tag.

For M, retain the endpoint and its approach sector. The three original reflex vertices are (x₂,y₁), (x₃,y₂), and (x₁,y₃). The other seven vertices are convex. Contact in the relative interior of a surviving edge gives the smooth-wall case. At a collision, retain every incident original feature. At the six-gap test point the tags are M, H, E, D. Both marks reach convex corners.

## Which test reaches the most labels?

M occurs on 3,917 of 3,969 above-shoulder labels, 1,929 of 1,953 equal labels, and 3,849 of 3,969 below labels. That gives 9,695 of 9,891 before gluing placements. The count includes the interiors in the denominators. For *any* subset of labels still needing coverage, at most 196 lack M. The earlier table gives conditional coverage within labels, so subtracting all labels touched by a sufficient test would give a spurious count of the unresolved set.

Here is the hand count. For both marks to avoid the boundary, horizontal gaps 1, 4 and 5 must survive. They protect the source's left wall and both side walls of the bottom target. In addition, B must survive unless S lies strictly below y₃ in the limit. The remaining conditions are exactly

    y_T−y₀ > 0,    y₃−y_T > 0,    y_S−y₁ > 0,    y₄−y_S > 0.

Indeed, each mark stays inside a terminal rectangle under these conditions, except possibly S on its right mouth. There the strict ordinate inequalities put S inside the room if y_S<y₃; the positive target width keeps remote walls away.

Above the shoulder, horizontal gaps 3 and 6 are free. Vertical gaps 1 and 6 must survive. Among gaps 2 through 5, either 3 or 4 survives, or both 2 and 5 survive. This gives 4(12+1)=52 labels. At the shoulder the count is 4·2·3=24. Below the shoulder, if gap 5 survives, B is free and the count is 8·12. If gap 5 vanishes, B and vertical gap 6 must survive, giving 4·6 more. The total without M is 52+24+120=196.

Every other tag misses more than 196 labels. For G, make horizontal gaps 1 and 4 vanish: both marks hit boundary, leaving no interior mark. For T, preserving horizontal gaps 1 and 4 and vertical gaps 2 and the last gap gives at least 640 labels without collapse. For L, H, E or D, requiring the corresponding coarse dimensions positive leaves at least as many choices. For E, for instance, preserve horizontal gap 6 and vertical gap 4. The count measures structural reach. It gives no estimate of the share of rooms or the cost of proving a tag.

## Uniform lemma to test and stopping result

The proposed boundary-mark lemma would supply one explicit ε>0 in the independently normalized room. If either interior mark lies within ε of the room boundary, its specified pair would be lit in every placement. This includes simultaneous collapses and every approach sector. Such a lemma would give a collar at each M label. Its plausibility cannot be inferred from the label count.

At the convex-corner test point, use the [d269 half-period equations](threshold-uniformity.md#the-half-period-reference). The terminal images have travel 2J+σa and height 1+ηt modulo two, with σ,η independently ±1. At reference slope 1/2, their signed residuals are

    1−J + ηt − σa/2  (mod 2).

For odd J, every nearest residual has absolute value at most t+a/2. D269 already picks the largest positive one. Thus the four signs give no uniform positive lower bound. On the increasing branch used there, F+4e>h. A later target at travel u>4 cannot have residual at most h on that branch. Other sufficient tests may cover such offsets.

Even J gives residuals near an odd integer. This choice changes what the path must clear. For example, use the permitted centered launch α=1/2 and write the slope as 1/2+e. The first gate imposes |e|<h/b. Suppose the residual F+ue reaches a value near +1 from |F|<h. Before the target it crosses 1/2. At contacts j congruent to 3 modulo 4, the reference height is 3/2 modulo two. These contacts occur on the far side. The nearest such contact to that crossing has residual within 2|e| of 1/2. For sufficiently small h the crossing is more than two travel units from either endpoint, since |e|<h/b. If the far opening depth (y₃−y₂)/R exceeds 2h/b, that contact lies in the opening or at its corner. The analogous residues for a crossing of −1/2 are j congruent to 1 modulo 4. Larger odd target representatives must also pass one of these half levels. The six-gap face permits this opening depth since b tends to three and the two passage gaps have unrestricted relative size.

Consequently an image near the corner can require a small-residual argument or a separate far-opening argument on the very same face. The four-image rule alone supplies neither a uniform bound nor a dark pair. I stopped before attempting a case-dependent proof. No room, ray, or label search was run.

## Coverage after d269

[D269 (SOUND)](../../d269-review-threshold-uniformity/review.md) covers a neighborhood of one M/H/E/D point. Its normalized-gap radius is 10⁻¹³. The review separates the following residuals:

- **Interior thickness.** A gap below 1/12 and h≥10⁻¹² puts a placement outside both K(12) and d269. This is an interior coverage condition, with no new degeneration tag. The recorded sequence for 1000≤m below about 5·10¹¹ is in this layer. The [horizontal identity](README.md#a-partial-degeneration-lemma) already lights that sequence for every real m≥1000. The identity supplies no collar for the whole layer.
- **Mark contact (M).** A mark can reach an outer wall at fixed positive h, such as t→0 at h=1/100. The cover table's left-wall estimate applies only under its own hypotheses.
- **Corner plus pinch (M/H/E/D).** At the adjacent six-gap point a,t→0. The target reaches the convex corner. The four-image calculation above still applies.
- **Other surviving ratios.** The same M/H/E/D label permits α near 1/3, 2/3 or 1. The half-period estimate and large-denominator alternative in d269 give no uniform collar there. Other surviving b,c,a or t can also leave its box.
- **Other faces and placements.** D269 supplies no general result for them. Retain the applicable cover-table tests and the seven incidence tags.

[D270 (SOUND WITH GAPS)](../../d270-review-two-passage/review.md) gives a non-effective two-passage result conditional on marked EMM. The H tag on 8052 still lacks a general lemma. The proposed generalization requires comparing the pinching passage's parallel class with cylinders outside its band at the seed. The [four-check audit](pinch-check.md) finds a shrinking outside run at every 8052 H face. It leaves band isolation unresolved for constant algebraic ratios.

## D271 scope count, 2026-11-30

| Placement | Intact M | M with room degeneration | Intact G alone | Interior, no tag | Non-M with room degeneration |
|---|---:|---:|---:|---:|---:|
| Above shoulder | 77 | 3,840 | 3 | 1 | 48 |
| At shoulder | 25 | 1,904 | 1 | 1 | 22 |
| Below shoulder | 71 | 3,778 | 9 | 1 | 110 |
| **Total** | **173** | **9,522** | **13** | **3** | **180** |

Intact means every original wall gap stays positive. Counts precede gluing placements. Each free mark coordinate can stay strictly between its wall levels or meet either endpoint. That gives 81, 27 and 81 intact labels respectively. To avoid M, T has two choices: keep its abscissa interior and stay above the floor, possibly reaching y₁. S has two choices above the shoulder, one at it and five below. Below, S can reach x₁ in the interior at either y₂ or a level strictly between y₂ and y₃. This gives 4, 2 and 10 intact non-M labels. Each placement includes one untagged interior.

Under marked EMM, [d271](../../../../../qclass-closure/bbbb/mark-boundary.md) would cover all 173 intact M labels locally if its proof passes review. Among room degenerations, [d269](threshold-uniformity.md) covers its five-gap neighborhood, the [left-wall rule](cover-table.md) covers the region 8PRx_S < BH², and the [pinch audit](pinch-check.md) adds zero whole H labels.

[Theorem S](../../d70-writeup/RESULTS.md) covers all distinct interior pairs in strictly simple real rooms with at most eight walls. The 8052 limit C=0 retains ten walls, and [d169](../../d169-review-d15r3/checks.log) leaves three placements open on mask 986.
