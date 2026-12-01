# State of the problem: 22-wall minimality

Last updated: 2026-11-23
`coordinator-log.md` in this directory. Research led by Peyton; this
directory holds the coordinator's 2026-11-09 to 2026-11-11 programme.

## Target

The minimum wall count of a strictly simple room on the square lattice
(axis-parallel and 45-degree walls) with a dark pair of interior points is
22. A 22-wall orthogonal room with exactly one dark pair is known. Daniel
set this scope on 2026-11-09; general polygons are out of scope.

Status: **conjecture**. The orthogonal case (W <= 20, so r <= 8 reflex
corners) is the core.

## Proved (AI-reviewed, not refereed)

| Result | Where |
| --- | --- |
| Every pair is lit in rooms with at most 8 walls, any real side lengths. | `d15-small-r/`, `d15-review/` |
| In a lattice room, all rational pairs lit implies all real pairs lit. | `d16-real-to-rational/`, `d16-review/` |
| Rooms with k <= 6 transparent points and W <= 21 are lit (computer-assisted). | `preprints/restricted-minimum-k6/` |
| No common parity factor separates interior pairs at r <= 8. Per-class and rigid factors stay open. | `d2-review/` |
| Triangle bounds: (1,2,5) exact 32; 30-60-90 exact 27; 45-45-90 at least 22. | `d7-review/` |
| Full families over a whole base stratum contain no dark room pair. | `d19-23-review/` |

## Proved, not yet reviewed

- Band lemma: inserting a row of height a multiple of 2 L p / gcd(q, 2L)
  preserves a lighting path (`d28-band-stabilization/`; Astra confirmed).
- Covering certificates prove whole one-row families lit (`d28`).
- Theorem R: a run 3 or more rows tall admits no parity factor (`d30`).
- One-parameter families satisfy the integrality constraints of Theorem X
  (`d24-one-parameter/`).
- Wall formula for glued rooms: W(P) = d (W(R) - 4) + 4 + 2 n3 (`d31`).

## Computed

- Census: no dark pair at W <= 21 among all rooms of area <= 20
  (945 million rooms); W <= 24 at area <= 19 has only the known room (`d9`,
  `d29`). Diagonal census to 32 half-tiles (`d11`).
- Adversarial search: about 892,000 rooms to area 900, no dark room at
  W <= 20 (`d26`).
- Smallest dark room with a run, glued-copy class: W = 28, unique (`d30`,
  `d31`).

- Thickenings of Monteil's dark slit room (19/20 sides, 45-degree walls):
  2,245 strictly simple variants, 2,076 with W <= 21, 468 million lattice
  pairs, none dark (`d42-slit-thickening/`). Lighting paths reflect off
  the thickened wall.

- Resolutions of Monteil's pinched dark 22-gon (slide 4, 45-degree
  walls): 5,867 strictly simple variants at scales 1 to 12, 500 with
  W <= 21 and 666 with W = 22, 1.54 billion lattice pairs, none dark
  (`d53-unpinch/`). Lighting paths reflect off the new wall.

- Relaxed-room laboratory (`d55-relaxed-lab/`): 8.3 million orthogonal
  rooms with slits and pinches, area <= 15; 5 dark pairs (the 22-wall
  room's and 4 in slit rooms, 3 of those by hand proof), all certified
  by Par. No uncertified dark pair. Corpus too small to count as strong
  evidence for "dark implies fold".

- Certificate check (`d46-cert-check/`): no room with W <= 20 and corners
  in >= 3 parity classes has same-class interior lattice marks certified
  dark by Par, Cut or Rig over the unit pillowcase. 13.3 billion rooms and
  52.7 billion pairs at W = 20 (areas 21 to 40, after the refereed filter
  F*), plus 471 million rooms at W <= 18; 0 positives. Scope after d47 and
  its d48 referee: holds for rational marks over every odd-index
  pillowcase P_Lambda (Lambda >= Z^2 + ZS + ZT, normalized room), except
  possibly different-class marks at W = 20 with coarse area 20 (residue
  D20, a finite check, not run). The (2,4,4) triangle base adds nothing.
  Open: even-index pillowcases (rooms with an even axis gcd, half-integer
  marks, the 45-degree base); d49 with its d50 referee closes lattice
  marks there (n_R <= 16, then the censuses) and odd sheared bases. The two
  remaining finite checks ran on 2026-11-17 (`d56-final-check/`): D20
  (169.7 million rooms, 285 million pairs) and non-lattice marks over
  index-2 and index-4 bases (945,884 rooms, 5.24 billion pairs). Every
  pair is lit by a verified path; 0 certified. So no strictly simple
  orthogonal lattice room with W <= 20 has a rational pair certified
  dark over any pillowcase base (computer-assisted; d47-d50 lemmas have
  one referee each).

## General polygons (2026-11-12)

- Wall formula for any rational fold base: n = 2 + d (k - 2) minus the
  regular points over vertices with p_i = 1 (Astra, `d32-fold-minimum/`).
- Apisa-Wright Thm 3.6 (read at source): off torus covers, dark pairs fold
  to one point of Q_min or are periodic points. Lattice rooms are torus
  covers, so the square-lattice core is untouched.
- Weak spots below 22: (1,3,4) pi/8 triangle, proved W >= 17; finite (F <= 50); no dark room at W <= 19 (`d34`), W = 20, 21 open; earlier: no dark room
  to k = 8 extra tiles; (1,4,5) pi/10, proved W >= 21, no dark room to
  k = 10 (`d33-134-rooms/`).

## Second proof of the certificate theorem (2026-11-15)

Fold enumeration (`d52-fold-enumeration/`, refereed in
`d54-review-d52/`): 106 quotient shapes and 4,710 disc covers at r <= 8,
0 positives, at every area, about 30 CPU-minutes, no room enumeration.
Independent of d46's code, of F*, and of the k <= 6 theorem; shares
Theorem U, R3, Fact L and the d39/d43 reduction (with the d9 census for
essential Rig). At r = 9 the only room certified by three Par
certificates is the 22-wall room with its one pair; Rig-certified rooms
at r = 9 are not covered.

## 45-degree rooms (2026-11-15)

Certificates over the (2,4,4) triangle base exist (Par, Rig; no Cut), but
the area bound is 8W - 8 tiles (160 at W <= 21) against a census bound of
32, so no certificate-side theorem follows (`d51-triangle-base/`,
unreviewed). Cause: cone points of angle 3 pi/2. The 45-degree half of
the target is compute-only (`d11`).

## The open core

Plain statement: on the square grid, the d2 audit excludes one fold type at
W <= 20: a common parity factor that separates the pair. It doesn't exclude
per-class factors (a different factor in each direction class) or general
rigid factors (`d2-review/review.md`, lines 57-84; corrected 2026-11-12).
Every dark room ever found comes from a fold. Off the lattices,
Apisa-Wright Thm 3.6 proves "dark implies fold"; it excludes torus covers,
which is exactly our case.

Why AW fails here (Astra, `d35-aw-torus/`): its proof needs a finite set
of periodic points and shortest saddle connections. On a torus cover,
rational points are dense, so that input is empty. The finite replacement
is the SL(2,Z) orbit of the marked square-tiled surface, which turns
illumination into finitely many horizontal visibility tests. The missing
step is compatibility across directions. First lemma to try,
**per-class amalgamation**: if each class partition B_b, B_c, B_d
separates the pair, so does B_* = B_b v B_c v B_d. Pure combinatorics
can't prove it (12|34 against 13|24 is a counterexample), so it needs the
geometry. Astra's estimate: 35% that this programme yields "dark implies
a separating parity factor" at r <= 8.

d36 (`d36-amalgamation/`, unreviewed): amalgamation is proved when the
class quotients are Galois (not the case for the known dark rooms). A
one-class separating quotient forces area <= 5r, so any amalgamation
counterexample at r <= 8 has area 21 to 40: a finite check, not yet run.
The hard step is still open: turning "B_x identifies a lift pair" into an
actual ray in class x.

d37 (`d37-visibility/`, unreviewed): conditional theorem. If, in every
fibre of every class quotient, one visibility component holds a strict
majority of the affine-return orbits ("joint majority"), a dark pair
yields per-class certificates. The hypothesis is not derived from r <= 8.
Structural fact: normalized rooms with area > 5r have no canonical
certificate at all, so they must be proved lit directly. Astra's next
step: the degree-three one-class fibre lemma. Estimate 30%.

d38 review (`d38-review/review.md`): d35 and d36 hold, with a scope gap
(the 5r bound needs corners in at least 3 parity classes). d37's
joint-majority hypothesis is FALSE at r = 4: in the 12-wall cross, one
class fibre holds a pair that is dark in that class (Cut certificate)
while the room is lit through another class. So the d37 theorem is not
progress, and a class-by-class visibility route can't work alone.

d39 (`d39-mixed-class/`, unreviewed): Cut never appears in a fully
certified dark triple, and essential Rig at r <= 8 forces area <= 20
(already censused). So, within scope, certified dark pairs reduce to
three per-class Par certificates over the unit pillowcase B: the d36 amalgamation problem (d43 review: correct, but only for certificates over B; coarser-pillowcase certificates and rooms with <= 2 corner classes are not covered). Per-class
completeness ("x-dark implies a certificate") stays open; it fails for
non-normalized presentations (cross scaled by 3). Estimate 25%.

d40 (`d40-thick-thin/`): a size reduction must map integer-marked dark
rooms to integer-marked dark rooms inside a fixed box, and must work
after gcd normalization. The obstruction is slope conservation: one slope
must fit every doorway's phase. Next lemma if resumed: two-door shadow.

Every route reduces to the **lit side of the same-fibre conjecture**: a
pair with no separating factor cover is lit. Equivalently, an
SL(2,Z)-orbit classification of square-tiled surfaces with two marked
points. No published theorem covers it (`d27-free-group-lit/`).

The most concrete reduction: **rigidity** (a pair is lit whenever two
identical adjacent rows or columns avoid it) at W <= 20 would confine
counterexamples to an 11 x 11 box. It holds for every known dark room below
28 walls and fails at 28.

## Thin-corridor obstruction (2026-11-18)

Witness mining at W = 10 (`d57-witness-mining-r3/`): 0 of 578 open
pairs closed for all real sizes. Lemma U (unreviewed): a point at depth h
in a corridor of width w needs at least 2 sqrt(dh/(Hw)) - 2 reflections,
and 563 of 578 pairs have such a corridor. So no finite set of lighting
paths proves the target at any W >= 10, lattice rooms included. Any proof
needs a limit argument at thin corridors (corridor -> slit), the same
degeneration as Monteil's slit room.

Corridor-limit lemma (`d58-corridor-limit/`, unreviewed): for the 10
door pairs at W = 10, thin corridors are lit except on a non-empty
double-resonance set (all 10 instances built there are lit by short
paths). Chains: a density argument works when every strip is a full
channel and breaks at other hubs. Lattice rooms sit on resonance sets,
so the resonance analysis is the crux.

## Q-class closure (Astra, 2026-11-18)

`.context/qclass-closure/` (computer-assisted; coordinator sample check in
`d71-check-qclass/`): every strictly simple orthogonal lattice room with
W <= 20 that has a parity class with only corner points lights every pair
of interior lattice points, same or different class (780,565 rooms,
3,933,192 pairs). So 22 walls is exact for that class. Open: BBBB rooms
(all four classes have an interior or smooth wall point), area >= 21;
non-lattice marks; 45-degree rooms.

`d72-cylinder-test/`: Astra's common-cylinder criterion holds on all 747
pairs in the 9 known true BBBB rooms (exact SL2(Z) orbit test). Its only
failures (11 pairs in d64 rooms with a proper factor, smallest cov446) are
visible axis-parallel pairs on a cylinder boundary, so a closed-cylinder
variant survives everything tested. No proof route from r <= 8 seen.

## Results record

Start with `d70-writeup/RESULTS.md` (2026-11-18): theorems with status,
counterexamples, the reduction chain, the open statement OL, dead ends.

## Strategy step-back and tower test (2026-11-18)

`d59-strategy/`: no published result applies. Candidates (a) few
directions, (b) surgery induction and (d) orbit closure are dead; (c) an
effective bound restates the target. Best route was the tower branch of
the group route (FH*, lift-or-certify up the block lattice). Estimate
(GUESSED): about 5% provable with current tools.

`d60-fh-star-test/` (COMPUTED, rerun by the coordinator): on cross12,
dumb12, R22 and P6, distinct images lit in a minimal factor always lift
(weak reading, 0 violations); the strong reading is false. Equal images
fail: no lift exists when the factor has no regular point over the target
class (PROVED for the R22 5-block factor). At the pillowcase every pair has
equal images, so the tower only relocates the target to "equal images,
uncertified => lit", which needs a fold-converse lemma about paths through
factor poles. Route 1's group half carries no hard content.

## Fold converse (2026-11-18)

`d61-fold-converse/` (lit direction PROVED, reviewed sound with fixable gaps in d62;
tests COMPUTED and rerun): for equal images in a factor N, light comes from
the live component K of the image point: at most two pole-end partial
involutions (path K) or the monodromy around K (cycle K), restricted to
2-cycles for corner avoidance. 0 disagreements with ground truth on 405
named-room rows. The open step is the realization lemma over the canonical
factor N_x = Q/B_x (degree <= 36): equal images, no Rig or Cut => some
basis joins S~ and T~. That lemma plus d46/d52/d56/d16 gives the W <= 20
orthogonal target.

`d62-review-d61/`: d61 lit direction sound with fixable gaps (state maps
on sheets; quantify the realization hypothesis); independent billiard check
0 mismatches. `d63-realization/`: the realization lemma equals "x-dark =>
certificate" for same-class pairs and needs room hypotheses (d14 n = 10,
cross scaled by 3). Case N_x != B is finite (area <= 8r; enumeration not
run, needs approval). Case N_x = B is per-class Lemma H, the old dead end.
0 counterexamples on 722 test pairs.

`d65-nx-equals-b/`: the per-lift-pair lemma is false (S10, 12 walls,
half-turn symmetric: delta-pairs dark and uncertified at x = b, d; room pair
lit). Lemma M: such pairs are swapped by a room symmetry. `d64-finite-case/`
(approved enumeration, 27 CPU-min, completeness checked): in all 2,800 rooms
with W <= 20 and some class with 1 < deg N_x < n, every same-class interior pair is lit, so the
finite case is closed by computation. But per-target realization fails on
830 rows (smallest room 1843, W = 12). The usable form is pair-level:
"dark at every target => certified". Open: that form when N_x = B.

`d66-pair-level/`: pair-level chain written. The one open lemma OL:
in rooms R* (r <= 8, area >= 21, every class has N_x = B or Q), any two
interior same-class lattice points are lit at some target with N_x = B. No
certificate can exist there, so OL is a pure lit statement; it is infinite
(every normalized room with area > 8r is in R*). Per-target forms fail
inside R* too (cov4181, cov4269). Relay lemma handles symmetric pairs.
Remaining: asymmetric rooms (Lemma H territory). Also open: different-class
pairs (G1), non-lattice rational marks (G2); d64 unreviewed.

`d67-review-d64/`: d64 sound with fixable gaps; independent billiards
light all 6,680 pairs; own brute force to n <= 16 matches. `d68-one-target/`:
OL's one-target sub-case is empty (two Q classes force area <= 2r + 2 <= 18).
Rooms with one Q class have area <= 4r + 4 = 36 (finite; closable by an
approved bounded search). Open: all R* rooms with area 21-36 (BBBB and BBBQ; finite, never
enumerated) and BBBB rooms with area > 36 (infinite). Corrected 2026-11-18
after d70: d68 shows area > 4r+4 forces BBBB, not that BBBB needs it.

## Dead ends (don't repeat without a new idea)

Bounded reflections; Lemma H via monodromy groups; finite-blocking theorems
(lattice rooms are torus covers); EMM finiteness (ineffective); enumeration
by area; twisting one-parameter families; band stabilization with bounded
periods; rigidity without the wall bound; counting and rank bounds from the
Astra exchange (`d25-astra/`); absolute thick-thin size reduction (scaling makes it equivalent to the target; `d40-thick-thin/`). Multi-parameter covering certificates: work for two parallel bands (`d41-two-param-cover/`), but crossing row/column parameters aren't periodic and degenerations need unbounded P, so they don't scale to W <= 20.
- Gate-box route (d230–d233, closed 2026-11-25): one-axis lattice criterion is exact but bounded one-axis lists can't bound the area (d233); the two-axis lattice model is false; the two-list union leaves an unbounded region undecided (l1-two-list-chart.md). CORRECTION 2026-11-25: that region is lit by the x-monotone list at m = 2 to 6 (d234-route-exploration/); the two-list step is reopened until 2026-11-26 20:00 HST, so the two-list union is not a dead end yet.

## If you resume

Bring a new idea for the lit side, then test it first against P6 (`d30`)
and the 22-wall room. Searches need Daniel's approval and caps.

## Large-room route (2026-11-20)

Details: d70-writeup/RESULTS.md §11 (consolidated 2026-11-20, d88).
- Reviewed: condition (i) for n ≥ 120, r ≤ 8 (d78, d79); irrational marks lit
  for n ≥ 120 (d80); D58 placement, chains, reversals (d76, d77).
- Open core (superseded by the d82 line below): condition (i) for 21 ≤ n ≤ 48
  (d81 got n ≥ 49, reviewed in d82); different-parity pairs; 45-degree.
- d82: midpoint-necessity.md is a sound algebraic lemma, but dark ⇒ (ii-alg) is OPEN.
  Open core: show one of ≥ 2⌈2n/3⌉−16−⌊n/2⌋ off-class candidates is reached by a real path (r ≤ 8).
- 2026-11-20 update: d81 reviewed in d82, so (i) holds from n ≥ 49; open for 21 ≤ n ≤ 48.
  Cylinder certificates reviewed (d84) and close U2; the 12-wall crosses defeat them (d87: sound; one cross pair proved lit, the rest finite evidence).
  Shadow budget on Q: true without a constant (d86: sound, citation fix needed), but the gap is on the
  cover U, whose genus grows with area. Open target: hidden count on U ≤ αn + K, α < 5/6
  (α < 3/2 for n ≥ 120). Details: RESULTS.md §11.
- Dead end: per-corner route charging (shared-reflex.md); bounded-length shadows (d85).

## Effective route status (2026-11-21)

Reviewed tools: effective corridor (d124), large-rectangle access (d125), band absorption and CRT placement (d128). cov279 stretches are closed for all pairs when 3 ∤ q (d127). Reviewed obstructions: threshold methods fail on cov279 (d126), and no fixed direction menu works for τ₀ ≥ 5 (d129). No reflection bound, even at τ₀ = 3 (d130). No horizontal band-passage bound (d131; vertical and mixed decompositions open). Primitive dark flats split into axis factors (d133, conditional on d132). Finite-flat theorem: logic sound, but it needs Filip-type algebraicity for strata with marked points, which has no located source (d132). marked-algebraicity.md supplies it (d134, sound with medium gaps); the semialgebraic parameter map (d132 gap 2) remains. The finite-flat theorem extends to 45° walls (d135). An explicit-H census is infeasible (d136). Corner-orbit rigidity holds but is generic (d137), so it gives no area bound by itself. Current attempt: bound the covering degree d of rigid dark rooms by cylinder avoidance (area = cd/8 for mixed rooms; area 20 needs d ≤ 160 or 80). Correction: d39's area-20 bound covers only essential-Rig certificates, not d137 rigidity, and the mixed 45° census has gaps at 25–40 half-tiles (rigidity-area.md). Earlier attempt: parametric definability of the dark relation (Presburger via uniform interval-exchange acceleration). Estimate 10–12%.

**Census coverage gap (d138, 2026-11-22).** The d11 mixed census enumerates canonical45 rooms, whose diagonal walls lie on x ± y ∈ 2ℤ. Rooms with one diagonal intercept even and one odd (e.g. M, area 27/2) are not equivalent to any canonical45 room, and d9 doesn't cover them. So the 45° census claims hold only for canonical45 rooms. Closing this needs a census run, which needs Daniel's approval.
The 45° similarity maps these rooms to canonical45 rooms of twice the area (d139), so d11 covers them only through original area 8. Area 20 needs A/B pairs at N = 34–80 and A–B pairs at every N.

**Midpoint folds closed (d140–d142, 2026-11-22).** No translation quotient blocks all lift pairs by half-turns at W ≤ 23 (d142). R22's darkness is a path-dependent 2-adic parity argument, not a midpoint fold. Current attempt: the per-class fold converse via a reachability lemma (per-class-relay.md, in review as d143).
Per-class status (d144): at W = 20, two of the three primitive classes can be blocked for a lit pair (cov4181). Current attempt: a wall budget showing that blocking all three costs ≥ 22 walls.
Wall budget (d145): R22's darkness costs a corner-only site plus all 6 axial reflexes. BBBB rooms have no corner-only fiber, so a dark BBBB pair needs an obstruction with no clean fiber and no corner-only factor. Current attempt: prove that every developed-path exclusion factors through a corner-only quotient.

**Exclusion descent (d146, 2026-11-22).** Reviewed sound with gaps: cov4181's exclusion descends to its unique 4-sheet quotient with a regular blocked site, so only the some-site structure conjecture survives. BBBB rooms (universal-B_x definition) have no pillowcase factor of outer degree 2-4. Degree >= 5 is the open case.

**Cross fully lit (d147, 2026-11-22).** Reviewed: the b=7 odd cross is lit at all 2,346 interior lattice pairs, in the specified class for every same-parity pair (16 residuals closed by out-of-pencil slopes). Named-room evidence for reconnection on larger factors; not a general theorem.

**Deletion invariance (d148, 2026-11-22).** Reviewed: only the pencil-restricted form is refuted (DB55). Class-level form is open; evidence for it: all 272 pairs on 4 named rooms lit in all 3 classes. Single-arc <A^3,D^3> criterion verified (0 mismatches in 79,724 rows).

**Cyclic criterion (d149, 2026-11-22).** Reviewed sound with gaps: the per-slope criterion is exact on DB55, and the cusp reduction is finite but has index > 100,000 there, so it isn't a usable census. The open core is the existence of a first legal shot per orbit (Astra's local-global.md, Q97).


**Repair and density (d150, d151, 2026-11-22).** Both reviewed sound with gaps. Lighting a class reduces to one legal shot per marked affine orbit (d151), and a fixed route repairs by sliding crossings (d150). The open statement is unchanged: existence of a first legal shot per class in BBBB rooms, with no bound on its height.

**Uniform tail refuted at W=22 (d152, 2026-11-22).** No uniform corridor-length cutoff exists in general: R22 is dark at short arms and lit at long ones. Any finite reduction for W<=20 must be one-way descent (darkness survives shortening) or use W<=20-specific input. Descent is open (d153 running on its parity form).

**Open core restated (d154, 2026-11-22).** Every known darkness certificate type is already excluded below 22 walls. So W<=20 reduces exactly to certificate completeness: does every totally dark lattice pair in a BBBB room have a certificate of a known type? Gap bounds don't help with that. The orthogonal gap lemmas also don't extend to 45-degree walls.

**Constructive lemmas (d157, 2026-11-22).** Reviewed: every interior lattice pair in a two-rectangle room is lit within 6HD+5 reflections, and a terminal-cap lemma is proved conditionally. The open obligation is a slope interval clearing every mandatory door at once. d158's dumbbell shows large door denominators don't give one.

**Joint obstruction identified (d158, 2026-11-22).** The obstruction on a word aimed at T pairs the visits at times t and D-t (a time-reversal pairing). A far-cap reflection breaks the pairing in the dumbbell. The chain obligation: show that every W<=20 BBBB pair has an itinerary whose t <-> D-t pairing is broken, with a joint slope interval.

**Per-itinerary test (d159, 2026-11-22).** The joint-interval criterion is ordinary unfolding legality restated. The live question is an itinerary-length bound uniform or linear in the edge lengths, which would make each W<=20 skeleton a Presburger sentence (the decision run needs Daniel's approval).

- 2026-11-22 d161: adjacent-arm theorem sound with gaps; class = rectangle/L/T/plus only, no W 14-20 coverage. Estimate unchanged 10-12%.

- 2026-11-22 d162: stacked-hall theorem sound with gaps; first BBBB class at W 14-20 (tall halls only). DB55 is a two-sided stacked hall, so Astra's M2 (two-sided, all lengths) would cover it. Estimate unchanged 10-12% pending the d163 ledger.

- 2026-11-22 d163 ledger (computed; review d165): 4,574 W<=20 words; 6 COVERED, 4 PARTIAL, 4,564 OPEN. Astra's M3 target 1: rooms with dents in one direction only (1,020 words). Estimate 10-12%; report the ledger split beside it.

- 2026-11-22 d164 attacker: no dark pair in 10 stacked-hall edge rooms; extra mechanisms are multi-bounce hall paths and attachment-wall bounces (overhang, DB55). Estimate unchanged.

- 2026-11-22 d165: ledger reviewed sound with gaps; M1 done. Split 6 COVERED / 270 PARTIAL / 4,298 OPEN. Estimate 10-12%.

- 2026-11-22 d167: overhang-escape and nonspanning-entry sound with gaps; first non-hall mechanism, no ledger word moves. Split 6/270/4,298, estimate 10-12%.

- 2026-11-22 d166 (local joint criterion) and d168 (Ferrers W=10) sound with gaps. LLLLLRLRLR PARTIAL provisional on d169. Split 6/270+1/4,297, estimate 10-12%.

- 2026-11-22 d169: d15 r=3 table sound; W=10 has 578 open position-type pairs (Ferrers 1 ... two-bank 298). Split 6/271/4,297, estimate 10-12%.

- 2026-11-22 d170: Ferrers W=10 second region sound with gaps; residual is three named shapes outside all tests. Split 6/271/4,297, estimate 10-12%.

- 2026-11-22 d172: pyramid lemma sound with gaps. Split 6/273/4,295; W=10 now 0 COVERED, 4 PARTIAL, 4 OPEN. Estimate 10-12%.

- 2026-11-22 d171: d17 chord lemma reviewed sound; Ferrers union incomplete (infinite residual region, named rooms U1, U2, U2b). Split 6/273/4,295, estimate 10-12%.

- 2026-11-22 d174: floor-return tail sound; Ferrers still PARTIAL with an infinite residual (V1, V2, family). Split 6/273/4,295, estimate 10-12%.

- 2026-11-22 d173: word-independent winding test sound with gaps; R22 sits exactly at its rank-one equality. Missing: a delta lower bound, beam existence, and per-gate windows. Split 6/273/4,295, estimate 10-12%.
- 2026-11-22 17:15 d175 done: winding obstruction is strip-only; full per-gate windows light all named lit pairs. Astra parks winding (winding-assessment.md). Stopping rule fires: estimate 10-12% -> 7-9%. d176 opened on L1 subset-action branch.
- 2026-11-22 16:20 d176 SOUND: L1 subset-action branch closed. Open L1: natural action, primitive 21-48 squares, imprimitive, area bound. Estimate stays 7-9%.
- 2026-11-22 16:50 d177: 17 of 24 shear-box rooms confirmed; 2-300 unresolved (possible cap artifact, follow-up running).
- 2026-11-22 16:58 d178 SOUND: algebra cannot close the natural branch; L1 core = reachability of a swap pole. Estimate 7-9%.
- 2026-11-22 17:20 d177 done: 2-300 FAIL was a cap artifact. 17 of 24 shear-box rooms confirmed, plus 2-300's boxed pairs. Left: 4-244, 7-241, 8-239, 8-240, 9-240, 4-49, and 2-300 unboxed pairs.
- 2026-11-22 17:00 d179 SOUND, no L1 movement. Open L1 core: marked swap-pole reachability on the pair cover Y.
- 2026-11-22 19:20 d180 SOUND, no L1 movement. Y-cover line exhausted (d178-d180). Astra now on d112 end-chamber gluing + decomposition (large => lit).
- 2026-11-22 19:35 d181 SOUND: corridor tail = per-chamber open-end condition. L1 remaining: open-end lemma, W-dependent threshold, no-corridor rooms (DB55 top-line L=3 first). Estimate 7-9%.
- 2026-11-22 19:50 d182 SOUND: ray transfer and row-1 descent (qualitative). L1 now needs W<=20 input: a lit member on every single-gap ray, or a threshold bound. Estimate 8-10% (+1: first descent-type lemma).
- 2026-11-22 20:08 d183 SOUND: DB55 top-line L=3 fully lit for all H>=4 (first no-corridor family closed). Estimate 8-10%.
- 2026-11-22 20:25 d184 SOUND: semilinearity and per-family decidability for parallel/disjoint-perpendicular growth. Estimate 8-10% -> 9-11%. Open: row 4 (meeting perpendicular strips), bounded-gap drift, L3, N0.
- 2026-11-22 20:25 d185 SOUND: DB55 lit at odd L coprime to 5. Family-level; Astra stays on row 4.
- 2026-11-22 20:50 d186 SOUND: all four growth rows now have descent (row 4 qualitative). Qualitative L1 per chart assembled modulo finite-flat; explicit G open (dark-flat height bound). Estimate 9-11%.
- 2026-11-22 21:08 d187 SOUND: L1 = finite-flat (d132/d134 + classifying-map completion) + one estimate H(C). Estimate 9-11% -> 11-13%.
- 2026-11-22 21:30 d188 SOUND: mixed seed removes probe obstruction. H(C) needs occupied-crossing transfer (or bounded-modulus gate version). Estimate 11-13%.
- 2026-11-22 21:45 d189 PASS WITH CORRECTIONS: occupied-crossing route switching via fixed upper chamber (given one first-hit interval). Open: growing upper run, growing source depth d, two-gaps-per-axis. Estimate 11-13%.
- 2026-11-22 22:05 d190 PASS WITH CORRECTIONS: dark ⇒ a/gcd(a,2d) bounded (uniform in template scaling, growing d). Open: fixed-ratio growth a:2d, two-gap product, two growing upper depths, far roof opening. Estimate 11-13%.
- 2026-11-22 22:35 d191 PASS WITH CORRECTIONS (both): fixed ratio + fixed template ⇒ finitely many dark placements; dark product forces ratio proportionalities. Open: ratio→1 (a=1, d→∞), then fixed ratio with h/t bounded. Estimate 11-13%.
- 2026-11-22 23:05 d192 PASS WITH CORRECTIONS: h/t>H* lights all source depths. With d190/d191: fixed upper template at an occupied crossing ⇒ finitely many dark placements. Open: u or t growing with the lower box (comparable scales). Estimate 11-13%.
- 2026-11-22 23:30 d193 PASS WITH CORRECTIONS (3 notes): explicit area bound on both stretches u,t in the anchored overlap class, for lower-wing sources with transverse target approach. Open: source inside template-width column. Estimate 11-13%.
- 2026-11-23 05:38 d194 PASS WITH CORRECTIONS: first-entry lemma; inside-column source bounded when opposite side solid or H≥b. Open: H<b two-component return. Estimate 11-13%.
- 2026-11-23 07:05 d195 PASS WITH CORRECTIONS (partial, conditional strip return). Reviewer: crossing line fragmenting; Astra redirected to a crossing reduction theorem with a decreasing invariant. Estimate 11-13%.
- 2026-11-23 07:25 Daily audit (audits/2026-11-23.md): only L1 moved, qualitatively; ~25% busy work, ~40% fragmenting crossing chain. Resonance stopping rule fired: estimate 11-13% → 9-11%. New stopping rule in PROGRAM.md: numerical N0 for LLLRLLLRLR by 2026-11-24 20:00 or stop the crossing chain.
- 2026-11-23 08:55 d196 PASS WITH CORRECTIONS: stopping-rule test gives NO numerical N0 for LLLRLLLRLR (G(C) unbounded). Crossing chain stopped. Actual-area route judged not distinct; a real new route needs a darkness-preserving shrink. Estimate 9-11% → 8-10%. Awaiting Daniel on the next route.
- 2026-11-23 09:25 d197 CORRECT WITH MINOR GAPS: shrink-descent first test is a method limit for L1. Cap transfer works iff s·r ∈ hZ and fails in the parity class v2(h) > v2(s) + v2(Δy). The one-visit gluing criterion is exact. Estimate unchanged at 8-10%. Astra is on exterior induction (bbbb/l1-shrink-exterior-induction.md). Stop it if it needs a slope-denominator bound.
- 2026-11-23 09:40 d198 CORRECT WITH MINOR GAPS. Shrink-descent route stopped under its early-stop clause: transfer needs a slope-denominator bound. Cap avoidance is proved only for one or two adjacent columns. The route's limits are in bbbb/l1-shrink-route-limits.md. Both L1 descent routes (chart descent, shrink descent) are now stopped. Estimate 8-10% → 7-9%. Next route awaits Daniel; Astra is drafting a 1-page proposal.
- 2026-11-23 10:45 d199 CORRECT WITH GAPS: dark-structure route stopped (its lemma restates the goal at W ≤ 20). Kept facts: N = 29+6k for the d152 three-chamber family, which is primitive unless k ≡ 1 mod 5 or 7, so factor certificates are impossible there. Any L1 proof for such rooms needs a non-factor mechanism. Estimate unchanged at 7-9%. Next: lighting-tail form of L1 on the three-chamber family (the reversal problem), stopping 2026-11-26 20:00.
- 2026-11-23 11:00 d200 CORRECT: the d152 three-chamber family X=Y=3k+1 is fully lit for all k ≥ 1. This is the first positive L1 lighting tail on a family with no factor certificates (d199). Ledger unchanged at 6/273/4,295. Estimate unchanged at 7-9%: one family, and no W ≤ 20 mechanism yet. Astra is on the general pocket lemma (bbbb/l1-pocket-lemma.md).
- 2026-11-23 11:15 d201 CORRECT: pocket lemma and the aligned three-chamber theorem (any corridor lengths). Ledger split moves to 6/274/4,294: LLLLRRLLRRLLLLRRLLRR OPEN → PARTIAL. Estimate 7-9% → 8-10%: the first reusable lighting mechanism, which also separates R22 (no pocket). Astra is on neck phases (bbbb/l1-neck-phase.md). First open: a non-3×3 chamber, area 32.
- 2026-11-23 11:35 d202 CORRECT WITH GAPS: the 3×4 middle-chamber family is fully lit for all neck lengths. Correction: the word's first open area is 21 (e.g. three 2×3 chambers), not 32. Ledger unchanged at 6/274/4,294. Estimate unchanged at 8-10%. Astra is on the general chamber-size theorem (bbbb/l1-chamber-general.md).
- 2026-11-23 12:08 Long-neck lemma stopped at its 8-versus-9 step (bbbb/l1-long-neck.md, unreviewed). A 6-reflex room with arbitrarily long unit necks has no d201 pocket, so pocket absence can't distinguish R22. For unnormalized rooms, dilation makes an absolute-C tail equivalent to the whole problem. Six L1 routes today have found no 8-versus-9 mechanism. Estimate 8-10% → 6-8%. Strategy question sent to Daniel.
- 2026-11-23 12:45 d204 CORRECT WITH GAPS: the Presburger step of per-pattern decidability is false (quadratic gate conditions). Surviving form: eventual periodicity of the lit set per word (open). Estimate unchanged at 6-8%. Astra is writing the encoding assessment (bbbb/decide-encoding.md).
- 2026-11-23 12:55 One-neck cover test stopped (bbbb/one-neck-cover.md): the lighting-tail tools leave an unbounded parameter region uncovered even in the simplest word, LLLLRRLLLLRR. They don't scale to whole words. Estimate 6-8% → 5-7%. Theory routes have stalled. Astra is drafting a census-extension plan (design only) for Daniel's decision.
- 2026-11-23 13:00 d203 CORRECT WITH GAPS (chamber-general arithmetic test). The aligned layout stays open, and the ledger is unchanged. Final per-word review.
- 2026-11-23 13:12 WRONG CLAIM CORRECTED: L2 was recorded as "done to area 20", but d9/d29 tested only same-parity pairs at areas 17–20 (bbbb/census-parity-audit.md). Different-parity pairs are verified only through area 16. Gap fill (areas 17–20, different parity) is queued before area 21 in d205-census-a21.
- 2026-11-23 13:32 L2 MOVED (author claim, review d206 running): d205 lit all 1,604,242,406 pairs at exact area 21 (538,025,823 rooms, W ≤ 20) and backfilled 726,251,893 different-parity pairs at areas 17–20, 0 dark, 0 orbit referrals, every witness plane-replayed. 59 CPU-min total, far below the 0.7–3 core-day forecast. Area-22 forecast 2–4 CPU-hours (needs Daniel). Astra briefed on a BBBB area bound (target A ≤ 25).
- 2026-11-23 13:45 d206 CORRECT WITH GAPS: L2 complete through exact area 21 (area 21 all pairs + 17–20 different-parity backfill). Coordinator re-ran checks.py and replay.py (3,985/3,985 ok). ESTIMATE 5–7% → 6–8%: the census now reaches about area 25 at hours of CPU, so L1 needs only an area bound near 25, not an exact-closure proof. Area 22 awaits Daniel.
- 2026-11-23 13:52 L1 note l1-bbbb-area-bound.md (sha 0fdeb3c8): no unconditional BBBB area bound. Conditional: same-class dark pair has area ≤ 48 if hidden branches H ≤ 25. Two-class identity loses exactly ⌊v_out/2⌋. New: twisted-curve midpoint count 2d_e for different-parity pairs. Review d207 launched. Astra briefed: condition (i) for 22 ≤ n ≤ 48 (bbbb/l1-condition-i-low.md).
- 2026-11-23 14:00 d207 CORRECT WITH GAPS: identities and twisted-curve 2d_e count hold; H ≤ 25 restates the goal at n ≥ 49; area-25 condition is room-only. No L1 move. Estimate 6–8%.
- 2026-11-23 14:00 Astra: l1-condition-i-low.md (sha 2ae1ab4e) claims marked degree n−1 at prime areas 23–47 (Burnside); n=22 open. Review d208 launched. l1-hidden-branch-charge.md: per-corner charging stopped (no forced reflex; obstruction is the single straight developed direction). Astra briefed: direction density on the marked component.
- 2026-11-23 14:03 Astra l1-direction-density.md: straight-chord directions to a candidate are empty or dense (affine parabolic argument); no seed existence. Route stopped, not reviewed (standard). Open core = existence of one straight legal chord. Astra briefed: prove common-cylinder CC for r ≤ 8 (bbbb/l1-common-cylinder.md).
- 2026-11-23 14:10 d208 CORRECT WITH GAPS: condition (i) now at n = 22, 23, primes 29–47, n ≥ 49; open at composite 24–48. Candidate counts only; seed lemma still the core. Estimate 6–8% unchanged.
- 2026-11-23 14:12 Astra l1-common-cylinder.md: no finite direction menu (repeats d129); rim-CC equivalent to lighting; explicit two-reflection seed for the obstruction family. CC route stopped. New route: seed profile from area-21 rerun (approved area, extra logging only).
- 2026-11-23 15:31 Astra l1-seed-profile.md: area-21 rerun (46 CPU-min, all 1.60B witnesses recorded and replayed). Max first-found height 26 (sum-ordered traversal, not true minimum). Empirical conjecture: seed with one-axis travel ≤ 15 box spans, |p| ≤ 8Bx, |q| ≤ 8By. Unit-passage stretch lemma (same mechanism as d110) lights periodic extensions of 18/20 hardest rooms. Not reviewed (empirical + d110 overlap). Astra briefed: width-w insertion lemma (d110 open item), bbbb/l1-wide-insertion.md.
- 2026-11-23 15:52 Astra l1-wide-insertion.md (sha 7a54b169): replay period T = 2w|q|/gcd(|p|,2w|q|) at width-w cuts; terminal-rectangle collar lemma at every width (closes d110 open item for caps); ranks 11/18 lit at E = 80k, 1,440k. Review d209 launched. Astra briefed: re-aim threshold K for old pairs (bbbb/l1-reaim-threshold.md).
- 2026-11-23 16:05 d209 CORRECT WITH GAPS: width-w replay + terminal-cap collar lemma hold; ranks 11/18 lit on their progressions. Closes d110 collar item for caps. Residue restriction (E ≡ 0 mod P) remains the descent obstacle. Estimate 6–8%.
- 2026-11-23 16:10 Astra l1-reaim-threshold.md (sha 177ef668): all-residue re-aim s = (Ds₀+2wkN)/(D+kE) keeps every level within clearance, so retained pairs survive every E > wvM − D/k (removes d197 divisibility for retained pairs). All-pair tails: rank 11 E ≥ 7, rank 18 E ≥ 151. Remaining descent gaps: polynomial seed-denominator bound; collars for non-flat ends. Review d210 launched (also traces rank 11 at E = 1..6). Astra briefed: general collar.
- 2026-11-23 16:25 d210 CORRECT WITH GAPS: all-residue re-aim holds; rank 11 lit at every E ≥ 0, rank 18 at E ≥ 151. ESTIMATE 6–8% → 7–9%: first reviewed mechanism turning a finite base check into an all-length tail with no residue restriction; descent now needs general collars + seed-denominator bound (PROGRAM 'Insertion-descent route').
- 2026-11-23 16:32 Astra l1-general-collar.md (sha 37c15598): collar for arbitrary feet given a regular vertical first entry (K explicit, denominator ≤ 4B_y); rectangular-shoulder oblique extension; Λ-shear conversion (min component M ⇒ axial ≤ B_y^45·M). Review d211 launched. Astra briefed: descent skeleton (bands, slice classification, lemma list, A₁).
- 2026-11-23 16:50 d211 CORRECT WITH GAPS: arbitrary-foot collar (vertical entry) + shoulder extension + Λ-shear hold. Descent gap (a) narrowed to oblique entry from general upper chambers; gap (b) seed denominator open. Estimate 7–9% unchanged.

- 2026-11-23 16:55: d212 review of descent skeleton running. Astra on marked band selection (first open L1 step). Estimate 7–9%.
- 2026-11-23 17:10: d212 CORRECT WITH GAPS (re-run 54 PASS, 0 fail). Orthogonal L1 reduces to marked band selection + census through 121. Astra on marked selection. Estimate 7–9% → 8–10%.
- 2026-11-23 17:32: d213 review of marked-selection running. Astra on selection obstruction / multi-band lift. Estimate 8–10%.
- 2026-11-23 17:45: a22 request withdrawn (Daniel agreed). Next compute ask will be a scoped descent base, after d213 and Astra's obstruction note. No search approved.
- 2026-11-23 17:55: d213 CORRECT WITH GAPS. Single-band selection fails at 135/200 values of t on the staircase (open case t=15). Astra on the multi-band lift and the exact descent base. Estimate 8–10%.
- 2026-11-23 17:55: d214 review running (simultaneous lift + finite base F). Astra on ratio-space compactness. Estimate 8–10%.
- 2026-11-23 18:05: d214 CORRECT WITH GAPS. The open L1 step is the lift hypothesis (coverage) at areas 22+. Astra on ratio-space compactness. Estimate 8–10%.
- 2026-11-23 18:12: d215 review running (ratio compactness). Astra on the periodic-point obstruction. Estimate 8–10%.
- 2026-11-23 18:25: d215 CORRECT WITH GAPS. Astra on the periodic-point obstruction. Estimate 8–10%.
- 2026-11-23 18:33: d216 review running. Astra on dark ⇒ costly fold (Lemma FC route). Estimate 8–10%.
- 2026-11-23 18:45: d216 CORRECT WITH GAPS (scoping). Astra on dark ⇒ costly fold. Estimate 8–10%.
- 2026-11-23 18:55: d217 review running. Astra on the Relay lemma (regular off-class site ⇒ lit). Estimate 8–10%.
- 2026-11-23 19:05: d217 done. Relay lemma corrected (needs no separating factor). Astra on case (iii). Estimate 8–10%.
- 2026-11-23 19:14: d218 review running. Astra on the mod-4 cocycle → double cover. Estimate 8–10%.
- 2026-11-23 19:25: d218 done. Astra on the mod-4 cocycle. Estimate 8–10%.
- 2026-11-23 19:34: d219 review running. Astra on large monodromy (Jordan). Estimate 8–10%.
- 2026-11-23 19:45: d219 done (cocycle route closed). Astra on large monodromy. Estimate 8–10%.
- 2026-11-23 19:55: d220 review running. Astra on the cylinder-level criterion. Estimate 8–10%.
- 2026-11-23 20:05: d220 done. Astra on cylinder levels. Estimate 8–10%.
- 2026-11-23 20:14: d221 review running. Astra on twist-family existence. Estimate 8–10%.
- 2026-11-23 20:25: d221 done. Sync failing (GitHub unreachable); 9e3b4a3cd unpushed. Estimate 8–10%.

**2026-11-23 20:40.** d222 (twist-existence) in review. Astra on imprimitive n=22 branch. Primitive branch of L1 case (iii) at n=22 open; route decision reported to Daniel. Sync blocked by network outage (9e3b4a3cd unpushed). Estimate 8–10%.
**d222 reviewed:** twist-existence test correct (2 minor gaps); primitive n=22 branch still open.
**2026-11-23 20:50.** d223 (imprimitive-22) in review. Astra on seam-parity lemma. Estimate 8–10%.
**d223 reviewed:** imprimitive n=22 branch = symmetric rooms; correct, no closure. Possible symmetric-only a22 check awaits Daniel's approval.
**2026-11-23 21:10.** d224 (seam-parity) in review. Astra on affine-transfer lemma (primitive branch). Estimate 8–10%.
**2026-11-23 21:30 audit.** Estimate 5–8% (re-based). Single bet: affine transfer, deadline 11-25 20:00 or 2 notes. Reviews only for closures/general lemmas. Symmetric a22 check dropped.
**2026-11-23 21:45.** First pinned-pair closure reviewed (d225/d226). Astra on the general pinned lemma. Estimate 5–8%.
**2026-11-23 21:35.** Pinned-lemma framing corrected (blocker = global aim). d227 reviewing. Astra on interior-bounce sign theorem. Estimate 5–8%.
**d227 reviewed:** interior double bounce realizes (−,+). Next: sign-realization lemma combining end and interior bounces.
**d228 reviewed:** sign-cone theorem correct; R22 zero clearance is a parity obstruction. Astra on normal-form completeness.
**2026-11-23 22:10.** Presburger-encoding and parity-fold conjectures refuted (l1-excursion-normal-form). Astra on witness selection. Estimate 5–8%.
**d229 reviewed:** bounded-template witness selection works on both test families; open: figure-eight components (Astra on periodic corridor).
**2026-11-23 22:50.** Corridor reformulation refuted; residual = seed problem again. Route-stop recommendation to Daniel. Estimate 5–8%.
**2026-11-23 23:10 — PAUSED by Daniel.** Crons cancelled, Astra on standby. Resume options in PROGRAM.md (PAUSED section).
**2026-11-24 — pause lifted (Daniel).** Single route: gate-box lattice (d230). Stopping rule 2026-11-26 20:00 HST (PROGRAM.md).
**d231 reviewed (2026-11-24 22:45):** Lemma 1 (dual lattice = modulus relations) correct. Flatness (Lemma 2) is necessary for darkness only, and it is silent on every itinerary that revisits a slab and on the parabola subfamily m even, m | u−m ≤ 7m. Two coordinator claims in d230 and two decoupling claims are wrong (corrections log). Live step: exclude positive-dimensional dark flats with the exact projection test (Astra, l1-dark-flat-exactness.md). Estimate 5–8% → 4–7%.
**d232 reviewed (2026-11-24 23:10):** exact projection test on a dark flat, conditional tie lemma (a growing gap crossed once is tied to a second growing gap) and a length-independent coefficient bound are sound; 0 wrong. No closure and no N₀. First open case: a growing gap visited at least twice by every itinerary with equal periods. Astra on the minimal-support ray lemma (l1-minimal-ray.md). Estimate 4–7%, unchanged.
**2026-11-24 23:15.** l1-minimal-ray.md (unreviewed): no dark family with a free relative length is known; tie ⇒ symmetry is unsupported; singleton rays reduce to the seed problem. Excluding dark flats would give finiteness without an explicit N₀. Astra on the collapse lemma (l1-flat-collapse.md). Estimate 4–7% → 3–6%.
**2026-11-24 23:20.** Dark-flat line stopped: it overlaps d186/d187 and gives no explicit N₀ (l1-flat-collapse.md, unreviewed). Astra on the stopping-rule test: an explicit theorem for the whole six-reflex two-gate chart by exact coset tests (l1-two-gate-chart.md). Estimate 3–6%.
**2026-11-24 23:35.** Stopping-rule test, outcome (b) (l1-two-gate-chart.md, d233 reviewing): an unbounded lit family in the six-reflex two-gate chart where every witness needs about N/2 axial reversals, so no bounded list of vertical itineraries gives H(C). Last formulation before the deadline: maximal-rectangle itineraries with two winding numbers per visit (l1-rectangle-itineraries.md). Estimate 3–6% → 3–5%.
**d233 reviewed (2026-11-24 23:45):** the unbounded-reversal obstruction and its lit witness hold (0 wrong). Scope: vertical itineraries only; the witness is a monotone three-event itinerary in the other axis. First open case: a family where every witness needs unboundedly many reversals on both axes (Astra, l1-rectangle-itineraries.md). Estimate 3–5%, unchanged.
**2026-11-24 23:55.** Two-axis lattice model refuted (l1-rectangle-itineraries.md, unreviewed): switch ordinates between maximal rectangles have unbounded denominators. The lattice criterion is one-axis only. Last step of the route: joint vertical-plus-horizontal list theorem for the six-reflex two-gate chart, with an early-stop clause (l1-two-list-chart.md). Estimate 3–5%.
**2026-11-25 00:20 — GATE-BOX ROUTE CLOSED** by its early-stop clause (l1-two-list-chart.md): neither an explicit H(C) nor a two-list obstruction; an unbounded region stays undecided. No live route. Astra on standby, tick cron cancelled. Kept tools: d231 Lemma 1, d232 exact test and coefficient bound, d233 obstruction. Options that need Daniel: area-22 census (falsification), resonance-guided census (d230 Angle 2), or stop. Estimate 3–5% → 2–4%.
**d235 reviewed (2026-11-25 08:32):** the residual that closed the gate-box route is lit for every m ≥ 2 by an explicit x-monotone chord (A ACCEPT; B ACCEPT WITH CORRECTIONS, wording only). No H(C). First open case: arbitrary transverse gaps (displaced target lit at m = 2, 3, 4 by scan). Astra on the x-list miss set inside V (l1-two-list-rotation.md). Deadline 2026-11-26 20:00 HST. Estimate 3–5%, unchanged.
**2026-11-25 08:50.** Coordinator's rotation sketch refuted in part by Astra (l1-two-list-rotation.md): a class of the x-list can miss on an unbounded family with no short-denominator resonance of (e+1)/X. The miss is per class: at her named point other turn classes reach the excluded image (scan_classes.py). Open: whether the offsets of all turn classes form one coset. Estimate 3–5%.
**2026-11-25 09:16 — GATE-BOX ROUTE CLOSED, second time**, by the stop result of the turn-class brief (l1-two-list-turn-classes.md): each class of the x-list needs its own gate inequalities, so no single congruence gives an exceptional set. No full-list miss at any scanned point; no H(C). Kept: d235 (residual lit for all m). No live route; Astra on standby; tick cron deleted. Pending Daniel: immersed-disc control run, area-22 census, or write up. Estimate 3–5% → 2–4%.
**2026-11-25 20:00. d236 immersed-disc control (Daniel approved): no dark pair.** 857,156 pairs on 2,446,117 non-embedded immersed discs (W ≤ 20, area ≤ 16), all lit, 0 undecided; counts cross-checked by an independent enumerator through area 12. Planarity isn't shown to be load-bearing in this range. Control stopped. No live route. Estimate 2–4%, unchanged.
**2026-11-26 09:49. d237 dark-example census (Daniel approved): nothing new.** W = 22, 24, 26, area ≤ 16, all immersed discs: 1,015,031 pairs, one dark, the 22-wall room's. The dark corpus didn't grow, so no new test of 'dark implies fold'. Also stopped today: chord-count idea (l1-chord-count.md; discrepancy linear in X). No live route. Estimate 2–4%, unchanged.
**2026-11-27 22:55. TARGET CHANGED (Daniel): T10, the ten-wall theorem** for lattice rooms and lattice pairs at every size. W ≤ 8 is done (d15 Theorem S). Eight W = 10 words remain, 0 COVERED. First step: pyramid word outside wb ≤ ud, with later-image selection (d235) as the new tool. Stop rule 2026-11-30 20:00 HST. See d238-w10-theorem/README.md. W ≤ 20 estimate 2–4%, not worked.
**2026-11-27 23:05. T10 step 1:** pyramid not closed. Astra's unreviewed lemma lights the region g/L + bη/D < u; open region and a named gap room (area 285) are in d238 README. Exact one-pass check (d238/onepass.py): the gap room is lit on both axes at five widths, so the gap is in the estimate. Brief 2 out. Estimates unchanged: T10 10%, W ≤ 20 2–4%.
**2026-11-27 23:12. T10 step 2:** exact one-pass criteria and a reduction (both-miss rooms exist iff an inner tuple of 8 parameters fails two restricted tests), unreviewed. Second stop at the same blocker. **Paused: waiting on Daniel** to approve a bounded both-miss search over inner tuples. Estimates unchanged: T10 10%, W ≤ 20 2–4%.
**2026-11-27 23:32. Backward analysis (unreviewed sketch, d239):** proposed proof shape is fold test plus Jordan's theorem. The 22-wall dark room's cell group is imprimitive; two lit pyramids and 434 sampled census rooms are primitive. d238 chord selection paused. Waiting on Daniel: adopt this route and approve a census-wide fold test. Estimates unchanged.
**2026-11-27 23:48. CERTIFICATE ROUTE ADOPTED (d239).** Fold test on 1,385,108 census discs: 148 fold, including the dark room. Certificate FP fires on exactly 1 of 167,043 same-class pairs, the dark pair. Conjecture C: dark exactly when FP holds. Lemmas: A' (no FP at W ≤ 20, any area), B1 (Jordan), B2 (no certificate implies lit, open). Astra on A'. Stop rule 2026-12-02 20:00 HST. Estimate for W ≤ 20: 3–6% (guess, up from 2–4%).

## 2026-11-27 23:58 HST — certificate route closed; cert-a under review

- d239 closed: B′ is the d61/d217/d219/d220 blocker; no new leverage. k ≤ 2 leverage withdrawn (`bbbb/cert-b-short-steps.md`, arithmetic checked by hand).
- d240: one Opus review of `bbbb/cert-a.md` running (FP implies dark; A′: certificate-dark rooms have ≥ 22 walls at every area).
- Astra: idle by instruction unless she names a concrete construction for B′.
- W ≤ 20 estimate: 2–4% (was 3–6%; the route wasn't new).
- Open routes with a payoff sentence: none.

## 2026-11-28 00:13 HST — d240 verdict; backward chain (d241)

- d240: cert-a.md claims 1–4 CORRECT, claim 5 CORRECT WITH GAPS. A′ stands for interior same-class pairs. Gap: d9's room list is independently checked only through area 12; no human review of d9 found.
- d241: backward chain. Five ideas, all map to closed routes (d87, d59/d115–d117, d55/d237, d220, cert-b). New corollary to confirm: certificate-dark rooms have area ≤ W − 4.
- W ≤ 20 estimate: 2–4%, unchanged. No route to B′ with named leverage.

## 2026-11-28 08:12 HST — status
- Astra confirmed the area law in cert-a.md (appended, unreviewed): FP for interior same-class marks forces n ≤ 2r = W − 4 for every r ≥ 2. With d9, R22 is the unique certificate-dark room at 22 walls, conditional on d9's room list (independently checked through area 12).
- Astra applied the four d240 corrections. She is idle; B′ held.
- Waiting on Daniel: approval to recount rooms at areas 13–16. Estimate 2–4%.

## 2026-11-28 08:27 HST — d242: transitivity split and wall marks
- New framing: goal = TR (lighting is transitive on same-class regular points) + connectivity. TR is implied by "dark exactly when certificate"; no earlier note found on it (d14 covers x-lit only).
- Pilot on four named rooms: unreached = certificate-disjoint, no relay triples. Predictions held.
- Surprise: a hand-built 10-wall staircase (area 5) has two dark smooth-wall points, by a one-line parity proof. Interior marks are essential to the goal.
- Ask to Daniel: census-wide certificate and tracing test with wall marks. Estimate 2–4%, unchanged.

## 2026-11-28 08:37 HST — d242: census run with wall marks
- Ran the certificate and tracing test on 634,779 embedded rooms (W 22–26, d237 list) and a 12,802-room d9 subset (area ≤ 12). Zero reached certificate pairs, zero unreached pairs without a certificate, zero relay triples.
- Dark pairs with wall marks: 4 in the 22-wall room (known from d60); in the subset, 8 wall–wall at W = 12, 4 wall–interior at W = 16, 30 at W = 22.
- New necessary condition: a W ≤ 20 proof must use that both marks are interior (16-wall room with one interior mark dark).
- Correction: the d236 list has no embedded rooms; no W ≤ 20 embedded list exists. The full W ≤ 20 run needs the enumerator and Daniel's approval.
- Astra's tr-split.md (unreviewed): TR + connectivity split is exact (E = E*, E* = P); certificate minima 10 and 16 walls with wall marks; triangle test fails as an iff; all nine reflex corners of the 22-wall room are individually necessary.
- Estimate 2–4%, unchanged. Nothing moved it: the result is evidence for the conjecture, not a step of B′.

## 2026-11-28 08:56 HST — d243: lift signature (new idea, tested, closed)
- Tallied which of the four mirror lifts of each interior pair is lit, on the d9 subset and the d237 list. 8 of 62,669 pairs outside the 22-wall room have an unreached lift.
- Two causes cover all of them: the half-turn midpoint (odd-odd lift), and a fold that forbids by quadrant even when block sets overlap.
- Per-lift counting gives no 8-versus-9 step (prediction S3 failed). Route closed.
- Open question sent to Astra: can fold (three lifts) plus midpoint (fourth lift) make a pair dark with overlapping block sets, and which earlier note covers it.
- Estimate 2–4%, unchanged.
- 2026-11-28 09:01 HST: Astra answered the d243 question. By-quadrant rule false (28-wall counterexample, replayed). Mixed fold-plus-midpoint darkness isn't excluded, but any nontrivial quotient forces area ≤ W − 4 (her claim, unreviewed), so it can't be a gap at W ≤ 20. No open route.

## 2026-11-28 09:11 HST — d244: private blockers (new idea, tested, alive as a conjecture)
- On all 47 known dark pairs, the number of private blockers is at least 3(1 + interior endpoints); tight at 10, 16 and 22 walls.
- In the three smallest dark rooms every reflex corner is the midpoint of a two-step route from S to T.
- No mechanism that produces blockers for a general dark pair. One question sent to Astra (bounded-length chords near a dark point).
- Estimate 2–4%, unchanged.

## 2026-11-28 09:54 HST — d245: chord count near a dark target (new idea, closed at the prior-work check)
- No run. The asymptotic form equals the cusp-frequency statement (d180). The exact identity restates darkness.
- Kept (unreviewed): a one-sided route is a cylinder rim, so d244's private-blocker count is a rim count.
- No open route. Estimate 2-4%, unchanged.

## 2026-11-28 10:20 HST — d246: which corners are private blockers (tested, closed)
- Every private blocker is an off-class reflex corner whose three cells lie in three blocks of the canonical partition (47 of 47). The converse fails on 11.
- So d244's packing bound restates the certificate count. No route to B' from it. Per-class bound K3 is false (12-wall pairs split 0/2/2).
- No open route. Estimate 2-4%, unchanged.

## 2026-11-28 14:26 HST — d247: two-step chords and connectivity (tested, closed)
- Lighting between same-class marks is one two-step chord in all but 32 of 380,920 tested pairs. Those 32 use a four-step chord.
- Connectivity (E* = P) equals E2* = P and involves no blocking, only midpoints. Transitivity is where blocking enters. The census barely tests transitivity.
- No open route. Estimate 2-4%, unchanged.

## 2026-11-28 14:53 HST — d248: census of scaled rooms (run, closed)
- No dark interior pair in 12,802 stored rooms scaled by 2 and 3: 9,157,871 pairs, 9,115,037 of them at W <= 20, areas up to 108.
- Control and independent replay passed. No proof step follows.
- No open route. Estimate 2-4%, unchanged.

## 2026-11-28 16:17 HST — d249: direction orbit versus Nielsen class (run, closed)
- The pure-braid orbit of a room's corner tuple is the whole class (group and four conjugacy classes) in 8 of 8 named rooms with 5 to 8 cells.
- The marked version is the affine-stabilizer action, route B, already dead (d91). No proof step follows.
- No open route. Estimate 2-4%, unchanged.

## 2026-11-28 16:26 HST — d250: review of Astra's census-free threshold (SOUND)
- An FP certificate for interior marks needs r >= 9 (W >= 22) and n <= 5r/3, proved without the census. Opus review: SOUND, six Low wording fixes.
- Astra also wrote fp-certificate-theorem.md, an independent d9 recount (180 bins match), staircase-first-contact.md, and fp-22-uniqueness.md (unreviewed).
- The open half is unchanged: whether every dark pair has a certificate. Estimate 2-4%, unchanged.

## 2026-11-28 19:09 HST — d251: review of Astra's uniqueness proof (SOUND WITH GAPS)
- R22 is the unique 22-wall FP room without enumeration. One Medium gap (reflection versus unit translation between copies), repair known. Forwarded to Astra.
- The certificate half is now proved by hand up to that repair. The open half is unchanged. Estimate 2-4%, unchanged.

## 2026-11-28 21:31 HST — d252: marked affine action (run, closed; question sent to Astra)
- In 12 of 12 primitive rooms the pure affine group acts as the full symmetric group on each class's regular lifts. R22 splits into pair orbits 9 (dark) and 6. 99.1% of stored rooms are primitive.
- Open statement: M is the symmetric group for every primitive room. With one visible pair of lifts it lights every same-class pair in primitive rooms.
- Estimate 3-5%: the open half now has one exact group statement with evidence, and no proof.
- Correction 2026-11-28 21:49 HST: Astra's 13-by-1 strip (cell group D13, M = C6) refutes the statement for primitive groups in general. Surviving form needs the cell group to contain A_n. Astra stopped at d99's marked-return blocker. Estimate back to 2-4%.

## 2026-11-28 22:50 HST — d253: affine pair orbits versus fibers (run, closed)
- Dark rows: pair orbits respect fibers in 46 of 46. 42 rows are corner-only classes with M = S_4 and every lift pair dark.
- Imprimitive rooms: 94 of 111 have several pair orbits inside one block; 13 of those have no symmetry. The affine route does not extend to imprimitive rooms.
- 12,690 of 12,691 primitive stored rooms have a cell group containing A_n. The exception has cell group A5 on 10 cells and M of order 4.
- Estimate 2-4%, unchanged: the route is bounded, and no proof step was added.

## 2026-11-28 22:52 HST — d254: adversarial test of the A_n statement (run, closed)
- Five rooms chosen to break it (three strips with a bump, two rectangles with a bump) all have M symmetric on every class.
- Evidence 17 rooms, no proof step. Estimate 2-4%, unchanged.

## 2026-11-28 23:06 HST — d255: exact M on Astra's two obstruction families (run, closed)
- Clipped rectangles: M symmetric at h = 4, 6, 8, 10. The lost swap belongs to one cusp.
- Two-ended strip room: M mixes the ends at L = 2, 4 and 30. Her orbit test passes in the full group at L = 30.
- Evidence 23 rooms, no proof step. Estimate 2-4%, unchanged.

## 2026-11-28 23:14 HST — idea round, no compute
- Three ideas closed from recorded results (RESULTS.md, "Three ideas closed without compute"). Estimate 2-4%, unchanged.

## 2026-11-28 23:46 HST — d256: review of two-arm-phase-matching.md (closed)
- Eight-reflex pinned pair lit at every length: SOUND. Mirror-partner lemma: SOUND WITH GAPS (two Medium). No High.
- One named r = 8 family closed area-uniformly. Estimate 2-4%, unchanged: one pair of one chart.

## 2026-11-28 23:57 HST — two-arm follow-up
- Second eight-reflex pinned pair lit at every integer length (coordinator traces at six lengths). General admissibility inequality stated. Word-class question open. Estimate 2-4%.

## 2026-11-29 00:10 HST — two-arm hard case lit
- The six-reflex convex-blocker family defeats the up-to-up far passage only. Roof and floor passages light it at 10 traced lengths. Estimate 2-4%.

## 2026-11-29 00:24 HST — nonflush two-arm lock lit; sizing answer
Astra's `two-arm-nonflush-lock.md` defeats every single far-wall excursion on a 20-wall room. The coordinator's n-excursion path (n in [133, 260], slope near 265/n) lights the pair; exact traces at 10 points over six lengths. Hand derivation covers every integer L >= 1, unreviewed. Astra's sizing answer: the pinned-pair route gives finiteness only, no census-sized B(8). Estimate stays 2 to 4%. Decisions with Daniel: pyramid search or pause; record the conditional theorem as the fallback.

## 2026-11-29 00:36 HST — second-return note checked
Astra's `two-arm-second-return.md` lights the nonflush pair at every L > 0 with two far-wall contacts and gives a cyclic-gap sufficient condition. Coordinator traces at five lengths reach T. The open L1 question for two-arm charts is now phase coverage: do r <= 8 corners guarantee compatible launch phases at some contact count? Question on that is with Astra. Estimate stays 2 to 4%.

## 2026-11-29 00:58 HST — density guess refuted; first-principles pass
Astra refuted the coordinator's density guess (every excursion count fails on 0 < s < 1/256 in the nonflush room) and wrote two unreviewed notes: a 16-interval first-return partition and a finite rational test over all excursion counts for supplied near legs. A first-principles pass by the coordinator re-derived six structural ideas; each is already recorded (d221, d215, d132, d211, d212, d35, d216, d220, d89). No new leverage. Estimate stays 2 to 4%. Decisions with Daniel unchanged.

## 2026-11-29 01:24 HST — second first-principles pass, 10-wall focus
Theorem S stops at r = 3 because Lemma B needs a flat door end (a mirror image of S in the corridor wall line). The coordinator's corridor derivation matches Lemma B and Lemma P and adds nothing. Four other ideas map to prior work (route B, d211, d89, t10-pyramid-2.md). No breakthrough idea; no new leverage. Astra wrote `two-arm-opposite-lips.md` and `r22-blind-recovery.md` (both unreviewed) and is working on the certificate converse. Estimate stays 2 to 4%. Decisions with Daniel unchanged: pyramid search or pause; conditional theorem as fallback.

## 2026-11-29 01:40 HST — conditional theorem recorded as the fallback
Daniel approved option 2. `d257-conditional-theorem/README.md` states it: if every dark interior lattice pair with W <= 22 has an FP certificate on its normalized grid (hypothesis H), then 22 walls is minimal and R22 is unique. Parts cite d250 (SOUND), d240 (CORRECT), d251 (SOUND WITH GAPS). H is the open core and stays unproved. Estimate for the unconditional goal stays 2 to 4%. Decision still with Daniel: pyramid search or pause.

## 2026-11-29 02:30 HST — affine route test
d258: in four thin rooms with A_n cell group, the affine action on lifts is the full symmetric group (prediction of failure was wrong). With the reviewed visible-pair lemma, proving "A_n cell group implies M = Sym" would light every same-class pair in every primitive room with n >= 73. Brief to Astra queued after her NP task. Estimate stays 2 to 4% until a proof step appears.

## 2026-11-29 02:45 HST: affine route narrowed to Lemma H
Astra's `giant-swap-bridge.md`: a 6-cell room has cell group S_6 but M = C_3; a 7-cell room has S_7 and M = S_3. The coordinator reran both with the unmodified marked.py (`d258-thin-affine-test/small.txt`). So 'A_n implies M = Sym' is false in general; d14 already had these as abstract exceptions. The live target is Lemma H (M transitive on unordered pairs) for primitive rooms with n >= 73. That is d99's open step, so the same-blocker rule applies: no new brief without new leverage. Estimate stays 2 to 4%.

## 2026-11-29 07:30 HST: pyramid search started (Daniel approved)
Found Astra's unrecorded mask761-proof.md (2026-11-28), a computer-assisted closure of mask 761 of the pyramid word. Solvers reproduce unsat; Opus review running in d259. Bounded search (d259/search761.py): 0 both-miss rooms among 30.7M inner tuples with sizes <= 18, 19 CPU-min. Astra briefed to write checkers for masks 763, 8051, 6131, 5111. Estimates: T10 10% pending review; W <= 20 2 to 4%.

## 2026-11-29 07:35 HST: mask 761 closed (reviewed)
d259 review: Astra's mask761-proof.md is SOUND WITH GAPS (presentation gaps only; the review closes them). Coordinator reran review_checks.py: 27 PASS, 0 FAIL. First reviewed closure toward T10 since Theorem S. Pyramid word still open on masks 763, 8051, 6131, 5111; Astra is writing their checkers for the approved search. Estimates: T10 10% to 12%; W <= 20 stays 2 to 4%.

## 2026-11-29 08:01 HST: pyramid search finished, no both-miss room
Four-mask search (d259): 0 both-miss rooms among about 88M placed rooms over masks 763, 8051, 6131, 5111; budget used 52 of 60 CPU-min. Astra says the 761 proof transfers to 8051 and fails to transfer to 763, 6131, 5111 (floor openings break the fixed folds). Next: Astra adapts the 761 method (necessary inequalities plus a solver certificate) to the three open masks and writes the 8051 transfer. Estimates: T10 12%; W <= 20 2 to 4%.

## 2026-11-29 16:36 HST: pyramid masks, Astra's notes in
- 8051: transfer of the 761 proof written (d259/mask8051-transfer.md). Opus review running (review-8051.md).
- 6131 and 763: infinite families (p >= 11) where the vertical list is empty and every one-pass horizontal witness needs a growing number of reflections. The coordinator checked p = 24 in both rooms with onepass_masks.py: vertical empty, horizontal numerator 376 hits. Lit, but the fixed-witness certificate method can't close these masks. Astra proposes a nearest-progression rounding rule plus a solver certificate on the residual (763: C < B/2 with D > 2L, or C > 3B with D <= 2L).
- 5111: not started. Estimates: T10 12%; W <= 20 2 to 4%.

## 2026-11-29 16:42 HST: mask 8051 closed (reviewed SOUND)
review-8051.md: SOUND; coordinator rerun 26 PASS, 0 FAIL. Pyramid word: 761 and 8051 closed; 763, 6131, 5111 open. Estimates: T10 12% to 13%; W <= 20 2 to 4%.

## 2026-11-29 19:36 HST: pyramid word claimed closed; Opus reviews running
Astra's proofs for masks 763, 6131, 5111 (d259/*-rounding.md) use rounding rules plus solver certificates. Her same-model Codex reviews say SOUND. The coordinator confirmed each generator reproduces its SMT file and Z3 and cvc5 both return unsat. Two Opus reviews are running (review-763.md, review-6131-5111.md). If both pass, LLLLRLLRLR is the first closed W = 10 word. Estimates: T10 13%, pending; W <= 20 2 to 4%.

## 2026-11-29 19:49 HST: PYRAMID WORD CLOSED (reviewed)
LLLLRLLRLR is the first complete W = 10 word: masks 761, 8051 (earlier today), 763 (SOUND WITH GAPS), 6131 and 5111 (SOUND). Coordinator reran certificates and checks. W = 10 now: 1 of 8 words COVERED. The rounding-plus-certificate method is the new tool for the other seven. Estimates: T10 13% to 18%; W <= 20 stays 2 to 4%.

## 2026-11-30 05:44 HST: Ferrers staircase is the next word
Astra chose LLLLLRLRLR: d169 leaves 1 residual pair type (mask 4991) of 322, versus 21 for the next word. Her prediction: 60% it closes. First result (d238/ferrers-route.md, unreviewed): the residual pair is lit for widths 2,3,5,W and heights c,1,1,3, which covers V1 and d174's whole family. Open: arbitrary widths and heights; the bound relies on a midpoint source. Daniel approved her next step (two-sided gap test, algebra only). Estimates: T10 18%; W <= 20 2 to 4%.

## 2026-11-30 06:46 HST: Ferrers progress; 20-wall lemma under review
- Ferrers (d238/ferrers-signed-rows.md, unreviewed): the residual pair is lit whenever the gap vectors are proportional. An infinite family misses both rounding rows yet is lit by one fixed winding. A joint miss forces a < 7(d+e+b) and A < 7(P+C+B). Open: nonproportional gaps with dP > eC.
- W <= 20 (bbbb/sparse-regular-fibers.md): with r <= 8, a nontrivial quotient with exactly one regular point at each other parity forces lighting; the only case beyond the census is area 24, a mirror room. Checker rerun matches. Opus review running in d260. Estimates: T10 18%; W <= 20 2 to 4%, pending d260.

## 2026-11-30 06:52 HST: d260 SOUND WITH GAPS
sparse-regular-fibers lemma holds (r <= 8, one regular point per other parity forces lighting). Medium gap: same-parity census at areas 17 to 20 is d9 shooting, never independently audited (already noted in d206). That gap also touches R33 and the d257 support. Decision for Daniel: approve a bounded audit of d9 same-parity lighting at areas 17 to 20. Estimates: T10 18%; W <= 20 2 to 4%.

## 2026-11-30 07:04 HST: decision, audit deferred
Daniel: defer the d9 same-parity audit (areas 17 to 20) to a pre-publication task; focus stays on Ferrers with the rounding-plus-certificate method.

## 2026-11-30 07:09 HST: Ferrers closure claimed; Opus review running (d261)
Astra's d238/ferrers-clearance.md claims the Ferrers word LLLLLRLRLR is closed (last of 322 placement types). Coordinator reran verify_ferrers_clearance.py: 8 Z3 implications unsat, prescribed chord reaches target. Review in d261. Estimates: T10 18%, pending; W <= 20 2 to 4%.

## 2026-11-30 08:10 HST: FERRERS CLOSED (reviewed SOUND)
d261: Ferrers LLLLLRLRLR closed. W = 10 now 2 of 8 words COVERED (pyramid, Ferrers). Remaining: orthoconvex LLLRLLRLLR, spiral LLLLLLLRRR, halls LLLLLLRLRR, LLLLLRLLRR, LLLLRLLLRR, staircase band LLLRLLLRLR. Estimates: T10 18% to 25%; W <= 20 2 to 4%.

## 2026-11-30 08:40 HST: d262 proof generator
gen.py reproduces the mask 761 certificate automatically (7 witnesses, z3 and cvc5 unsat) and matches the exact sweeps on 600 hit lists. It stalls on the 5111 remainder because the z3 nonlinear counterexample query times out. Next lever: a cheaper counterexample oracle. Estimates: T10 25%; W <= 20 2 to 4%.

## 2026-11-30 08:49 HST: one-pass route closed for orthoconvex LLLRLLRLLR
d263 SOUND: an infinite mask-8052 family defeats one-pass chords. Astra's follow-up (wall-return note, unreviewed) defeats every single horizontal reversal too. Lit or dark is open; an exact named-room test awaits Daniel's approval. Estimates: T10 20%; W <= 20 2 to 4%.

## 2026-11-30 09:42 HST: compactness route alive (d265)
Real and lattice dark pairs are equivalent when one axis is commensurable (reviewed). Open: the degeneration lemma for induction on W, and the shared-irrational-field case. Estimates: T10 20%; W <= 20 3 to 5%.

## 2026-11-30 17:24 HST: finite-flat theorem rests on marked EMM only (d268)
d268 SOUND WITH GAPS: the marked-algebraicity revision closes d134 gap 1. With d267, the axial finite-flat theorem has no internal gap left. Its only unpublished input is marked EMM (Eskin-Mirzakhani 1.1 and LMW assert it). Existence only, no explicit bound. Estimates unchanged: T10 22%; W <= 20 3 to 5%.

## 2026-11-30 18:53 HST: 8052 boundary is thousands of faces
Cover table: about 4,000 face labels per placement; d269 covers one small box. Face-by-face route stopped; mechanism classification next. Estimates: T10 20%; W <= 20 3 to 5%.

## 2026-11-30 18:56 HST: first degeneration step reviewed (d270)
Two perpendicular pinching passages hide no dark pair (non-effective, marked EMM). First reviewed degeneration step of the compactness induction. Transfer needs passage band isolation. Estimates: T10 20%; W <= 20 3 to 5% -> 4 to 6%.

## 2026-11-30 19:46 HST: 8052 open core is room degeneration
d271 SOUND WITH GAPS: marks near the boundary of an intact <=10-wall room are lit (non-effective, marked EMM). On 8052 it covers 173 of 9,891 labels; 9,702 labels degenerate the room and stay open. Estimates: T10 20%; W <= 20 4 to 6%.

## 2026-11-30 20:37 HST: boundary route closed
Non-effective degeneration lemmas (d270, d271) reduce T10 to primitive rank-two loci plus the L1 height bound. Closed by the same-blocker rule. Both Astras idle. Estimates: T10 17%; W <= 20 3 to 5%.

## 2026-11-30 22:01 HST: back to word-by-word closure
Audit: compactness was already ruled out (d59). Cross-field pitches closed. T10: 2 of 8 words closed; Astra 1 and Astra 2 each take one non-8052 word. Stop rule 2026-12-03 20:00 HST. Estimates: T10 17%; W <= 20 3 to 5%.
**2026-12-01 05:21. T10:** stacked hall LLLLLLRLRR hit the thin-passage blocker (mask 6623 integer family; d238/stacked-hall-certificate.md). Astra 2 on LLLRLLLRLR; Astra 1 checking for leverage on 6623 or moving to rank 3/4. Estimates: T10 14%, W <= 20 3-5%.
**2026-12-01 10:52. T10 word route paused.** Every open chart needs an itinerary rule as inner gates move; lattice arithmetic decides it (mask5964-return-growth.md, bbbb/rauzy-gate-rule.md). All Astras idle. Estimates: T10 12%, W <= 20 3-5%.
