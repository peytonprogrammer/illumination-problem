# Conditional theorem: 22 walls is minimal if every dark pair has a certificate

Date: 2026-11-29. Author: coordinator. Daniel approved recording this
statement as the fallback result on 2026-11-29.

Status: a deduction from reviewed results. The deduction is three lines and
isn't reviewed. The hypothesis H is the project's open core. It isn't proved.

## Setting

A room is a strictly simple orthogonal polygon with integer vertices. It has
r reflex corners and W = 2r + 4 walls. A pair of points is dark when no legal
billiard path joins them. A legal path touches no vertex.

For a room and two marks, the normalized grid is the coarsest axis-aligned
rectangular grid that contains the vertices and both marks. The FP
certificate is defined on that grid for two distinct interior marks of equal
parity. For the definition, see
[the certificate theorem](../../../../qclass-closure/bbbb/fp-certificate-theorem.md).

## Hypothesis

**H(W).** In every room with W walls, every dark pair of distinct interior
lattice points has equal parity on its normalized grid and admits an FP
certificate there.

H(W) has two parts. Different-parity pairs are never dark (gap G1). Dark
equal-parity pairs have a certificate (the converse, route B', Conjecture C).
State the converse on the normalized grid. D240 shows that FP can fail on a
finer grid for a dark pair.

## Theorem

1. **Minimality.** Assume H(W) for every W <= 20. Then no room with at most
   20 walls has a dark pair of distinct interior lattice points.
2. **Attained.** The 22-wall room R22 has a dark pair of interior lattice
   points. This part needs no hypothesis.
3. **Uniqueness.** Assume H(22). Then every 22-wall room with a dark pair of
   distinct interior lattice points is R22 with its marked pair on the
   normalized grid, up to lattice symmetry and exchange of the marks.

Under H(W) for W <= 22, the minimum wall count for a dark interior lattice
pair is 22, and R22 is the only minimal room.

## Proof

1. Take a dark pair in a room with W <= 20. By H(W) it admits an FP
   certificate. An FP certificate forces r >= 9, so W >= 22. This contradicts
   W <= 20. Source:
   [the sharp area bound](../../../../qclass-closure/bbbb/fp-sharp-area.md),
   which uses no census. Review: d250, SOUND.
2. The marked pair of R22 admits an FP certificate, and a certificate implies
   darkness. Source: [cert-a.md](../../../../qclass-closure/bbbb/cert-a.md),
   claim 3. Review: d240, CORRECT. The d9 census also computed this pair as
   dark.
3. By H(22) the pair admits an FP certificate. At 22 walls a certificate
   forces R22 and its pair. Source:
   [the uniqueness proof](../../../../qclass-closure/bbbb/fp-22-uniqueness.md).
   Review: d251, SOUND WITH GAPS, one Medium gap, which the revised note
   addresses. The revision isn't re-reviewed. The d9 and d52 computations
   give the same uniqueness for their search ranges.

## What supports H, and what doesn't

- No counterexample to H is recorded at W <= 22.
- Every interior lattice pair is lit in every room with W <= 20 and area at
  most 21 (d206, computed, reviewed CORRECT WITH GAPS). H holds there
  with nothing to check.
- Among immersed discs with W = 22, 24, or 26 and area at most 16, the only
  dark interior pair is the R22 pair (d237, computed, not reviewed).
- Rooms with at most 8 walls light every pair of real interior points
  (d15 Theorem S, reviewed).
- H is open for W = 10 to 20 at area 22 and more. That set is infinite. The
  coordinator's estimate that the project proves H for W <= 20 is 2 to 4%.

## Scope limits

- Orthogonal walls only. Rooms with 45-degree walls aren't covered.
- Strictly simple rooms only. Pinched rooms and rooms with slits are out of
  scope.
- Interior marks only. Certificates with wall marks exist at 10 and 16 walls.
