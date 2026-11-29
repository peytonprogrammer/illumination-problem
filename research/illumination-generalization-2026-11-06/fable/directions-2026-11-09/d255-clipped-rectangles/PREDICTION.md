# d255: is M still symmetric on Astra's clipped rectangles?

Written 2026-11-28 23:00 HST, before any run.

## Question

`bbbb/l15-stretch-swap.md` (Astra, today) proves that in the 4×h rectangle minus its northeast cell, with h ≡ 2 (mod 4), d252's third base cusp gives no swap on class (1,1). At h = 6 that cusp acts trivially. Her note leaves the full group M open. Is M still the full symmetric group at h = 6 and h = 10?

Payoff sentence: if M isn't symmetric at h = 6 (cell group of prime degree 23), the statement "contains A_n implies M symmetric" is false and the affine route closes. If M is symmetric, the lost swap is a property of one cusp and the statement survives the first proved obstruction.

## Prior work

d252 (L15 is h = 4: M symmetric, 168 tuples), d254 (five rooms), Astra's note above. No earlier M at h ≥ 5.

## Rooms

4×h minus the northeast cell, h = 4 (control), 6, 8, 10. Cap 100,000 tuples and 200 s per room. No lighting runs.

Method: M is symmetric on q lifts when it has one pair orbit, a Jordan certificate (a prime cycle of length at most q − 3, or a transposition), and an odd element.

## Predictions

- P1 (75%): M is symmetric on every class with q ≥ 2 at h = 6 and h = 10.
- P2 (80%): the cell group contains A_n in all four rooms.

## Stop result

M not symmetric on some class at h = 6 or 10 while the cell group contains A_n. Then tell Astra and close the affine route.

## Stage 2 (written 2026-11-28 23:00 HST, before the run)

Stage 1 outcome: P1 and P2 held. M is symmetric on all 16 classes, q up to 19 at h = 10.

`bbbb/visible-strip-pinned-orbits.md` (Astra, today) builds a 16-wall room with two ends joined by a unit strip of length L, area L + 28. She proves that pure multitwists with |p| ≤ 1 keep each even-even lift in its own end when L > 28, and leaves the full M open. Does the full M mix the two ends?

Payoff sentence: if M is transitive on the even-even lifts at L = 30, every lift's orbit has 25 elements, above her threshold 22, and her orbit test lights the pinned pair. Then the obstruction is a property of those generators, not of the group. If M keeps the ends apart, the affine route fails on a 16-wall room.

Rooms: L = 2, 4 (cap 100,000 tuples) and L = 30 (cap 5,000). A capped run uses only the returns found, a subgroup of M, so "symmetric" stays valid and "not symmetric" doesn't.

- Q1 (65%): M is symmetric on the even-even class at L = 2 and L = 4.
- Q2 (50%): the capped subgroup at L = 30 is already transitive on the 25 even-even lifts.

## Stage 3 (written 2026-11-28 23:04 HST, before the run)

Stage 2 outcome: Q1 held. At L = 2 and L = 4 the returns found (100,000-tuple cap) already give the full symmetric group on all four classes, so M mixes the ends. Q2 failed without information: at L = 30 a 5,000-tuple breadth-first search closes no return at all.

Avoidable expense: one run lost to a zsh word-splitting error, and the L = 30 cap was a guess. Breadth-first search finds no returns until the orbit starts to close.

Stage 3 uses returns that don't need the whole orbit: walk a word of length at most 2 from the base, repeat one twist until the tuple recurs, and walk back. These are conjugates of cusp parabolics, a subgroup of M. Limits: 3,000 twist steps per cusp, 280 s.

- R1 (60%): at L = 30 these returns are transitive on the 25 even-even lifts.

Amendment (2026-11-28 23:05 HST, after a depth-1 check at L = 2, before any L = 30 run): the first version twisted only by σ1² and σ2². All ten returns were the identity, because each cusp first closes at the full order of ab or bc. The third cusp type (the product σ1²σ2², the one in Astra's note) was missing. Added it. R1 unchanged.
