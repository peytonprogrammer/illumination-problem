# d248 predictions (written 2026-11-28 14:49 HST, before any run)

Advances: none of L1 to L4 directly. It tests the goal statement itself past the census frontier. Approved by Daniel ("ok go", 2026-11-28).

Payoff sentence: if a scaled room with W <= 20 has a dark interior pair, it resolves the W <= 20 goal (false) and changes the project's direction. If none has, it changes the estimate's evidence base: the first broad sample past area 21, in the regime where two-step chords stop explaining lighting (d247).

Prior work: RESULTS.md G2: 8,025 half-integer pairs lit in 11 named rooms; a larger run hit a 300 s cap with 117 pairs undecided. d239: scaled copies of the 22-wall room keep the dark pair, and the certificate must be read on the coarsest lattice containing vertices and marks. Census frontier: W <= 20, area <= 21 (d9, d205).

Scope: the 12,802 rooms of c3_le12 (W <= 22, area <= 12), each scaled by 2 and by 3. Marks: interior points of the fine lattice. Every same-class pair. Tracing levels (P, Q bound, steps): (12, 2), (12, 6), (40, 12), then (100, 20) and deeper on what remains. No other rooms, no other scales.

- S1 (95%): no dark interior pair at W <= 20 at either scale.
- S2 (60%): at scale 3, at least 1% of pairs have no two-step chord with P, Q <= 12.
- S3 (70%): some pairs stay open after (40, 12); all of them at W <= 20 resolve as lit at (100, 20) or one deeper trace.
- S4 (50%): the scaled 22-wall rooms show no dark interior pair either.

A pair counts as dark only with a certificate on its coarsest lattice or a complete decider. A pair that stays open after the deepest trace is reported as undecided, not dark.

Stop result: any undecided or dark W <= 20 pair goes to an independent check before it is reported as a counterexample.
