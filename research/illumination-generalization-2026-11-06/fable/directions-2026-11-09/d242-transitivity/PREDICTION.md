# d242 predictions (2026-11-28 08:25 HST, written before the run)

Advances: L1 (test of two statements that "dark exactly when certificate" implies). No lemma is claimed.

Payoff: if lighting among same-class regular lattice points (interior and smooth-wall) isn't transitive, or its classes are finer than the certificate fibres, then "dark implies certificate" is false and B′ is closed for good. If both hold, the goal splits into TR (lighting is transitive) plus a connectivity statement.

Named rooms only: the 22-wall room (dark.tsv) and the two area-14 fold rows (folds-d237.tsv lines 1 and 2). Bounded tracing, B = 60, K = 12. "Not reached" means dark up to the bound, not proved dark.

- P1 (90%): in each room, lighting among same-class regular points is transitive.
- P2 (75%): a same-class pair is unreached exactly when its block sets on the canonical partition are disjoint.
- P3 (85%): the 22-wall room has at least one unreached pair with a wall mark.

## Census-wide run (approved by Daniel, "ok go"; written 2026-11-28 08:30 HST, before the run)

Scope: embedded discs only in the d236 and d237 lists (area ≤ 16). Marks: all regular lattice points, interior and smooth-wall. Certificate test on the canonical partition, then bounded tracing with escalation (B = 12, 40, 100). Gate: a 1% sample first; if the forecast exceeds 120 CPU-minutes, stop and report.

- C1 (98%): interior–interior dark pairs are exactly the 22-wall room's pair.
- C2 (95%): no certificate-disjoint pair is reached by a chord.
- C3 (80%): every pair unreached at the last bound is certificate-disjoint.
- C4 (85%): no relay triple (transitivity holds on every room).
- C5 (70%): at least 1,000 dark pairs with a wall mark at W ≤ 20.
- Stop result: a pair unreached at B = 100 without a certificate goes to Astra's exact decider before any claim.
