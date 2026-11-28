# d243: lift signature of interior pairs (written 2026-11-28 08:54 HST, before any run)

Advances: L1 (test of a proof shape). No lemma is claimed.

Idea. A chord from S to T has a type: the parity of its bounces off vertical walls and off horizontal walls. The four types are the four lifts of T on the 4-copy unfolding X. A room pair is dark when all four lifts are dark. The signature of a pair is the set of lit types.

Payoff sentence. If interior pairs at W <= 20 have dark lifts, darkness on X exists below 22 walls, and the goal becomes "no pair loses all four lifts at r <= 8". A count "each dark lift costs c reflex corners" would be an area-uniform lemma shape with an 8-versus-9 step. If every interior pair at W <= 20 has all four lifts lit, or dark lifts ignore r, the idea is dead.

Prior work checked: d60 computes lift statements on four named rooms (FH*); RESULTS.md has no tally of lit lift types per pair (searched "lift signature", "four lifts", "half-dark").

Scope: tracing on existing lists only (d9 subset c3_le12, d237 list), the lists Daniel approved for tracing. Bounds (12,6), (40,12), (100,20). An unreached lift at the last bound is "dark at bound", not proved dark.

Predictions:
- S1 (70%): some interior pair at W <= 20 in the subset has a lift unreached at B = 100.
- S2 (90%): the 22-wall room's dark pair has signature 0000, and it is the only 0000 pair.
- S3 (50%): the smallest r among pairs with exactly k unreached lifts increases with k.
Gate: d9 subset and a 1% sample of d237 first. Forecast over 30 CPU-minutes for the full d237 list means stop and report.
