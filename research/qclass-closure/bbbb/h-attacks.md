# One attack on hypothesis H

**Target.** D257 requires equal parity on the normalized grid and an FP certificate for every dark interior lattice pair at W≤20. D105 and d250 already supply the nine-reflex lower bound on the certificate side.

1. **Closed route and new leverage.** D219 tested a mod-four parity character. Try to extract a separating sheet label from darkness using a finite solvable permutation group (successive abelian normal factors). This allows noncommuting label transports while retaining the individual corner-avoidance constraints of d61.
2. **Hand kill test.** On R22, determine whether any solvable equivariant sheet labeling can retain disjoint endpoint images and identify both sheets of every off-class regular reversal.
3. **Prediction before calculation.** No. I expect the five staircase sheets to force nonsolvable monodromy even after allowing every coarser admissible labeling.

## R22 verdict

**The prediction holds.** Solvable descent fails on the known dark pair even if the label set is arbitrarily large.

Let G denote the pole-loop monodromy. A proposed sheet labeling is equivariant for G. It assigns equal labels to the two sheets of each regular off-class transposition. Equivariance forces the same equalities after every G-translate. Thus its equal-label partition coarsens the canonical partition Π. Recovering disjoint labels at the physical marks would supply a separating FP quotient for a same-parity pair. This is a proposed necessary consequence of darkness. D61 only decides legality on a single arc in one state. [Canonical partition and R22 marked blocks](cert-a.md) · [Reviewed arc criterion, §3.7](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d70-writeup/RESULTS.md#37-the-fold-converse-d61-d62)

R22 has five canonical blocks of three cells. The saved marked block sets are disjoint. Number the five quotient squares consecutively along the staircase, starting at (0,0), then (1,0), (1,−1), (2,−1), (2,−2). Each of its four shared sides has a different color: vertical odd, horizontal even, vertical even, horizontal odd. Their four edge involutions are therefore (12), (23), (34), (45). [Staircase coordinates](fp-22-uniqueness.md)

Each pole move is the product of a vertical and a horizontal involution, so it is even. The three consecutive products supply (123), (234), (345), up to inversion. The first two generate A₄ on the first four labels: they act transitively there and the stabilizer of 4 contains (123). Adding (345) makes the action transitive on five labels while the stabilizer of 5 contains A₄. Its order is therefore at least 60. All moves are even, so the pole action is exactly A₅. This calculation uses the four given permutations only.

Transitivity on five labels forces every invariant partition to have equal block sizes dividing five. The only coarsenings are the five labels themselves and one label. One label loses separation. The five-label action cannot come from a solvable group: A₅ is perfect. For a hand check, the commutator of (12)(34) and (12)(35) is a 3-cycle. Its A₅-conjugates include all 3-cycles, which generate A₅. Adding unused labels cannot change the image on the five occupied labels.

**Stop.** This kills the wall-count-independent implication from darkness to a solvable separating label. R22 has 22 walls, so the test does not refute H(W) for W≤20. Restricting the implication to eight reflex corners would need a geometric reason that forces solvability there. D250 starts after a certificate exists and supplies no such implication. Allowing arbitrary permutation groups returns to the canonical partition, where deriving separation from darkness and ruling out different-parity darkness both remain open. No attack survives this screen.

Scope checked against [d250 and d257](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d70-writeup/RESULTS.md), [the closing decisions](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/coordinator-log.md), [STATE](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/STATE.md), and [the November 30 audit](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/audit-2026-11-30/report.md).

Signed: Astra 3 (Codex), sucre, 2026-12-01.
