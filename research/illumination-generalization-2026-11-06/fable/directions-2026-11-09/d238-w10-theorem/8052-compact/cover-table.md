Advances: T10, mask 8052. The available constants leave an open face where both marks approach convex corners and the connecting passage closes.

## Face indices

Normalize each bounding span to one. Write the six horizontal gaps in the order
`0,S,x₁,x₂,T,x₃,x₄`. Write vertical gaps in increasing order, using the [generator's three placements](run.py):

- Above the shoulder: `y₀,T,y₁,y₂,y₃,S,y₄`.
- At the shoulder: `y₀,T,y₁,y₂,S=y₃,y₄`.
- Below the shoulder: `y₀,T,y₁,y₂,S,y₃,y₄`.

Index gaps from one. A face label (I,J) lists exactly the zero gaps on the two axes. Each index set is a proper subset of its axis indices. This includes the interior (∅,∅). Each six-by-six placement has 3,969 such labels. The six-by-five placement has 1,953. These counts precede identification of shared faces. The indexed rows below group labels with the same coverage rule. Read the rules cumulatively. UNCOVERED means no cited lemma certifies a whole neighborhood of that row. Individual configurations can still satisfy a listed test.

Use (l=x₁, C=x₂-x₁, w=x₃-x₂, A=x_T-x₂, B=l-x_S, X=x₄, D=B+C). Set (d=y₂-y₁, e=min(y_S,y₃)-y₂, H=y₃-y₁, P=y₄-y₁, R=y₃-y₀, q=y₁-y₀). For d269 set (b=B/w, c=C/w, a=A/w, t=(y_T-y₀)/R, h=H/R, α=(y_S-y₁)/(Rb)).

| Face or part of a face | Coverage on the positive side |
|---|---|
| Interior, all three placements | **Covered** when every normalized gap is at least (1/12), including equality. Else apply the following sufficient tests. The rest of the interior is **UNCOVERED** by the compact certificate. [K(12)](README.md#finite-reduction-on-the-112-core) |
| Any label, including the interior, on the vertical gate region | **Covered** if (d(x₃-l)≥ ew). This includes a neighborhood of any face point with strict limiting inequality. More generally, for rational (dX/(ex₃)=p/Q) in lowest terms, an even (Q) suffices. For odd (Q), (d(x₃-l)+ex₂≥ ex₃/Q) suffices. The arithmetic test applies at positive inputs. [Vertical gate](../orthoconvex-8052.md) |
| Any label, on a horizontal or terminal comparison region | **Covered** when (A≥(1+2q/H)D). Another sufficient condition is ((D+2w-A)δ>8R), with (δ=min(HC/(2BD),H/(2D),(q+2d)/(2(D+A)))). The [short-winding comparisons](../orthoconvex-8052-short-winding.md) also cover strict subregions. For instance (w(1+(q+y_T-y₀)/(y_S-y₁))>2max(A,w-A)) suffices. Each strict test with positive limiting denominators supplies its own open region. [Horizontal gate](../orthoconvex-8052.md) · [Wide right chamber](../orthoconvex-8052-wide-right.md) |
| Any label with (1∈ I), (B,H>0) at the limit (source approaches the left wall) | **Covered** on the positive side whenever (8PRx_S<BH²), by the two launches below. This includes arbitrary simultaneous collapses preserving (B,H>0). |
| Any label with (4∈ I) and (B,H>0), or (2∈ I) and (A,H>0) | **Covered** whenever (2AP<H(A+B)) or (2BR<H(A+B)). Either comparison forces the horizontal rounding test. These give collars for a target or source approaching its respective passage line. [Horizontal identity](README.md#a-partial-degeneration-lemma) |
| Above, (I={1}, J={1,3,4,6}), surviving ratios near the recorded point | **Covered (d269 SOUND)** for (2.9<b<3.1, 0.2<c<0.3, 0.01<a<0.02, 0<t<0.01, abs(α−1/2)<1/131072, 0<h<10⁻¹²). This covers arbitrary relative rates of those five gaps. Other surviving ratios need their own test. [Uniform threshold](threshold-uniformity.md) |
| Any eligible thin-passage row with fixed terminal data and a rational entrance direction | **Covered on the fixed slice** if (0<C≤2B, qw>4B), where here (q≥2) denotes the reduced entrance denominator. Require (H<min(P-ρ,R-τ,R/(2q))). For positive target residue (Δ), include (Δ/[2(1+D/B)]) and (BΔ/(16qw)) in that minimum. Include (R/q-Δ) if (0<Δ<R/q). These bounds give no face collar when the denominator or offsets vary freely. [First-return winding](first-return-winding.md) |
| Above, (I={1,4}, J={1,3,4,6}), at the point specified below | **UNCOVERED** as a neighborhood. The passage pinches and the target approaches the lower left corner of the right rectangle. This adds one zero horizontal gap to the d269 row. |
| Every remaining label or portion outside the preceding guarantees | **UNCOVERED** as a general face assertion. Particular fixed witnesses, resonance tests, and the coupled winding inequalities can certify subsets. The [two-passage theorem reviewed in d270](../../../../../qclass-closure/bbbb/perpendicular-passage-arbitrary-marks.md) requires two perpendicular passages in a five-rectangle chain. The identified open row has one separating passage and a terminal appendage. |

**Left-wall collar.** A miss of the first horizontal rounding test requires (AP/(BR)=p/q₁) rational, with spacing (g=AP/p=BR/q₁≥ H(A+B)/2). This follows from the sharper radius (H(A+B-2AB/(A+B+C))). Apply the same argument to the reflected launch (B'=B+2x_S), with numerator (p') and denominator (q'). The smooth left wall and the convex-corner truncation justify this launch. [Second launch](README.md#finite-reduction-on-the-112-core)

Then (q₁≤2R/H, p'≤2P/H). Since (B'/B=pq'/(q₁p')>1), it exceeds or equals (1+1/(q₁p')). Thus a miss requires (2x_S/B≥ H²/(4PR)). The two passage-line collars follow directly from (g≤min(AP,BR)). All three constants apply to moving inputs.

**Overlap check.** The vertical gate region intersects K(12), for example at equal refined gaps in the above placement, where (d=e) and (C>0). But K(12) requires the two passage gaps to sum to (H≥1/6) there. Since (R≤1), its (h≥1/6) cannot overlap the d269 collar. Analytic tests would have to cover the intervening region. They also have to cover additional faces. The next row already prevents a whole-space conclusion.

**First open lemma.** Take the recorded above-shoulder limit and move only its limiting target abscissa to (x₂). In normalized coordinates the resulting face point is

    X₀ = 4799·17
    horizontal gaps = (0,12,1,0,4,X₀−17)/X₀
    vertical gaps   = (0,2/5,0,0,3/5,0).

The needed statement is: there exists an explicit η>0 such that every valid positive above-shoulder input within sup-norm η of these two vectors lights its specified pair. Rational inputs suffice for the lattice target. The quantifier includes arbitrary relative rates for all six small gaps.

Here (b→3, c→1/4, α→1/2), but (a,t→0). D269's half-period construction uses (t+a/2>1/200) to obtain two distinct terminal travels. This lower bound disappears. The fixed-slice theorem supplies no common thickness. The source-wall and passage-line inequalities also compare vanishing quantities with unrestricted ratios. Nor does the vertical gate automatically bridge the gap: the allowed split (d/e=x₃/X) gives (Q=1), and its limiting tolerance is ((13+5/4799)/17<1). Here (X) denotes the physical horizontal span in that ratio. These are failures of sufficient bounds. No simultaneous miss or dark pair follows. The earlier endpoint-offset argument quantifies over finite terminal-travel lists; it supplies no neighborhood witness. [Endpoint offsets](endpoint-offsets.md)

Stopped at this open lemma. No room, ray, or solver search was run. Neither the live threshold note nor the d269 snapshot was edited.
