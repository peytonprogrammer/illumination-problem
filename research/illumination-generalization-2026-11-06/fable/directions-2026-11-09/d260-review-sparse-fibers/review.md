# D260 review: one regular point at each other parity

Referee: independent Opus review, 2026-11-30. Note reviewed: [sparse-regular-fibers-2026-11-30.md](sparse-regular-fibers-2026-11-30.md), a snapshot of `qclass-closure/bbbb/sparse-regular-fibers.md`. Checker reviewed: [sparse-regular-fibers-2026-11-30.py](sparse-regular-fibers-2026-11-30.py). My own script: [independent_check.py](independent_check.py), output in [independent_check.log](independent_check.log). Author checker rerun: [checker-rerun.log](checker-rerun.log).

**Verdict: SOUND WITH GAPS.** The counting, the case split and the area-24 argument are correct. I tried to break each step and found no error. The one substantive gap is evidentiary: for areas 20 and below, the note relies on same-parity census verdicts that its cited review explicitly doesn't cover. The other gaps are wording.

## Gaps

1. **Medium. Census citation doesn't cover the areas used.** Location: "The existing census lights every eligible pair through area 21", linked to d206. The d206 review audits area 21 only. Its scope section says same-parity pairs at areas 17 to 20 rely on d9 phase-one shooting, "which this review didn't audit". The theorem needs those areas. The cases below area 22 that pass every count include (k, z, m) = (4, 2, 5) at n = 20 and (3, 2, 6) at n = 18 (see check 4). The fp-certificate note's independent recount matches only aggregate room and pair counts through area 18, not lit verdicts. d121 also records that the LIT verdicts come from one implementation. Fix: cite d9 for areas through 20 and state that its same-parity lit verdicts have one implementation. I didn't find an audit of those verdicts within this review's budget, so treat "unaudited" as a guess.
2. **Low. The m ≤ 4 exclusion is stated more narrowly than it holds.** Location: "If m≤4 and n>21 then k≥6 and z=1." The argument never uses n > 21. For z = 1, q = 2m − 4 ≥ 3 forces m = 4, and the fiber argument excludes m = 4 for every k. For z ≥ 2 and m ≤ 4, q = 2m − 2 − 2z ≤ 2 < 3. So the hypothesis is inconsistent whenever m ≤ 4, at every area. Saying so makes it clear that the m = 4, q = 4 case is excluded outright, not handed to the census.
3. **Low. The axis-separation step is compressed.** Location: "It cannot meet the reflection axis because its reflected interior would then overlap it." The precise reason is this: if a component crossed the axis, some mandatory edge on the axis would join a cell to its own mirror image. That mirror cell lies in the other component by the exchange step, so the two components would share a cell. One sentence fixes it.
4. **Low. "Act by involutions" should read "act by involutions or the identity".** Location: "Therefore all four moves act by involutions on the six blocks." The checker already includes the identity in `invol`, so the enumeration is complete.
5. **Low. The checker tests a superset, and the text should say so.** The checker requires transitivity of the four edge moves, not of the even subgroup G. It also skips the check that a label-fixing move between two cells of one component joins equal labels. Both omissions enlarge the tested set, so they're safe for a universal claim. My script confirms all ten actions have even subgroup S6, and no developed component has a fixed-label clash. The "sixteen inconsistent" count therefore matches a stricter test too.
6. **Low, scope.** The payoff statement in the brief reads "every nontrivial quotient has at least two regular points at some non-marked parity". The theorem gives that only for quotients in which every non-marked parity has at least one regular point. A quotient with an empty non-marked fiber and the others singly populated stays outside, as the note's last paragraph says. Keep that qualifier when you update hypothesis H.

## Checks

### 1. Riemann–Hurwitz counts

- **Genus.** Q is a sphere and Q → N is a branched cover, so N is a sphere.
- **Local degrees.** The local degree of N → B at a point divides every upstairs local degree above it. Upstairs degrees are 1, 2 or 3, so N → B has local degrees in {1, 2, 3}, all over the four poles. Riemann–Hurwitz gives q + 2z = 2m − 2. Correct.
- **kz ≤ 8.** Above a degree-three point of N, every point of Q has local degree 3, so Q → N is unramified there. That gives k distinct reflex corners per point. Correct.
- **z ≥ 1.** d10 Proposition R1 shows the only pillowcase factor of a wall-normalized room is B. A genus-zero factor with no degree-three point has only angle-π cone points and therefore four of them, so it's a pillowcase. Since m > 1, N ≠ B and z ≥ 1. R1 uses the same wall-only normalization as this note.
- **3m ≤ 4z + 10.** The marked fiber holds q − 3 degree-two points, using 2(q − 3) ≤ m sheets. Substitution gives the bound. Correct.
- **e bound.** e ≥ 3m/2 − 2z − 2, then m ≥ nz/r and z ≥ 1 with n ≥ 4r/3 give e ≥ 3n/(2r) − 4. Correct. This paragraph isn't used by the theorem.
- **Case split for n > 21.** z = 1 gives m ≤ 4. z = 2 gives m ≤ 6 and k ≤ 4, so km > 21 forces (4, 2, 6). For z ≥ 3, km ≤ (8/z)(4z + 10)/3 ≤ 176/9. Correct. The checker's `degree_rows` loop reproduces this for m ≥ 5.
- **N = Q.** Then k = 1, z = r ≤ 8 and m = n ≤ (4·8 + 10)/3 = 14. Every inequality holds unchanged, and the census range covers it.
- **Area 24.** q = 6. The marked fiber is (2, 2, 2). Two degree-three points at one other parity would need 3 + 3 + 2 = 8 > 6 sheets, so they sit at distinct parities. The types (2,2,2), (3,2,1), (3,2,1), (2,1,1,1,1) follow, and kz = 8 means exactly eight reflexes. Correct.

### 2. Marked fiber and census range

The q − 3 count follows directly from the hypothesis. The census covers every strictly simple room with W ≤ 20 at each area through 21 and every pair of interior lattice points, so it covers r ≤ 8. It enumerates all polyominoes, so a wall-normalized room is included with all its interior lattice points. See gap 1 for which parts have an independent review.

### 3. Area-24 argument

- **S6 on blocks.** The checker fixes the (2,2,2) representative and enumerates the two (3,2,1) elements. It finds 480 transitive tuples, all generating a group of order 720. My script repeats this for all 12 orderings of the four types and finds order 720 every time. The note's reason (branch loops can be chosen in any puncture order) is correct.
- **Uniqueness of the six-block partition.** The support argument is correct. Supports of another block system form a G-orbit of s-subsets. Under S6 that orbit has C(6, s) members, and C(6, s) ≤ 6 with 1 ≤ s ≤ 4 forces s = 1. On the example room, my script finds exactly one G-invariant partition into six blocks of four.
- **Edge moves on blocks.** Edge moves normalize G (eight-sheet §1). A normalizing permutation maps a G-invariant partition to another one of the same shape, so uniqueness fixes it. Correct.
- **Enumeration of edge actions.** The site product V_i H_j and the step direction in `develop` match the cell geometry. A brute-force canonical form over all 720 relabelings gives the same 10 classes.
- **Mandatory propagation.** A move that sends block L to L' ≠ L must move every cell of L, so the neighbor exists. The move direction depends only on (label, cell parity). A repeated (label, parity) state at two positions therefore gives an unbounded periodic walk. Mandatory edges are symmetric because the moves are involutions. My cell-center reimplementation reproduces 16 inconsistent (all by the boundedness test) and 24 consistent developments, each with 12 cells and two per label. None has an even-even interior site.
- **Every component contains label 0.** Within a block, every cell has the same mandatory moves, so a component realizes every path in the block graph. Transitivity makes that graph connected. Correct.
- **Mirror and axis.** A non-mandatory edge joins equal labels. Reflection in an integer line preserves edge parities, so it commutes with development and maps one component onto the other. The rest follows with gap 3. The axis lemma is the d79-reviewed one in eight-sheet §3.
- **Example.** My script confirms the example is strictly simple: connected, no pinch, no hole. It has 20 walls, corner-coordinate gcds of 1 and 1, and pole types (2^12), (1^4 2^10), (1^4 2^4 3^4) twice. Its quotient types are (2,2,2), (2,1^4), (3,2,1), (3,2,1). So the hypothesis is satisfiable at area 24, and the theorem isn't vacuous there.

### 4. Main theorem, case by case

- **m ≤ 4.** The hypothesis is never satisfied (gap 2). That includes m = 4 with q = 4: every fiber holds a degree-two point, so no fiber has room for a degree-three point, and z ≥ 1 fails.
- **m ≥ 5 and n ≤ 21.** The census settles these cases, subject to gap 1.
- **m ≥ 5 and n > 21.** Only (4, 2, 6) survives, and the area-24 argument proves direct visibility.

The conclusion is proved in every case, conditional on the census.

## Commands run

All commands ran in this directory, about 10 CPU-seconds in total. I used one named room, the note's prescribed area-24 example, and ran no searches over rooms or parameters.

- `cp` of the note and checker to the dated snapshots in this directory.
- `python3 -I sparse-regular-fibers-2026-11-30.py`: all assertions pass, 0.54 s user. Output in `checker-rerun.log`.
- `python3 -I independent_check.py sparse-regular-fibers-2026-11-30.py`: all assertions pass, 9.0 s user. Output in `independent_check.log`.
