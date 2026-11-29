# D250 review: fp-sharp-area.md (sharp area bound, census-free 22-wall threshold)

Referee: independent Opus review, 2026-11-28. Note reviewed: [snapshot-fp-sharp-area.md](snapshot-fp-sharp-area.md). Definitions: [snapshot-fp-certificate-theorem.md](snapshot-fp-certificate-theorem.md). Script: [checks.py](checks.py), output in [checks.log](checks.log), under 1 CPU-second. Predictions: [PREDICTION.md](PREDICTION.md), all confirmed.

## Verdicts

| Claim | Verdict |
|---|---|
| (i) A proper certificate forces z ≥ 3 | **SOUND** (wording gaps only, Low) |
| (ii) n ≤ 5r/3 | **SOUND** |
| (iii) r ≥ 9 (so W ≥ 22) without census | **SOUND** (wording gaps only, Low) |

I found no High or Medium findings. I tried to break each step below and every attempt failed. The remaining items are wording gaps that a reader can fill in one line each.

## Reading used

- "Proper" means k ≥ 2 for the canonical Π. Under the other reading (k = 1 included), z ≥ 3 still holds, since n ≥ 8 forces m = n ≥ 8 and z = 2 allows only m ≤ 4. The verdict doesn't change.
- z counts degree-three quotient points over all four poles, including a. The note's m = 3 and m = 4 cases handle the a-fiber correctly under this reading.
- "Marked quotient points" are the quotient cycles at a containing the images of the two upstairs lifts of a mark. They may be degree-one (poles of N) or degree-two.

## Step-by-step check

### (i) z = 2 exclusion

Common setup. Riemann–Hurwitz gives z = 2 ⇒ 3m ≤ 12. A degree-three point needs m ≥ 3, so m ∈ {3, 4} and q = 2m − 6 ∈ {0, 2}. Each quotient corner permutation is the product V_e H_f of the two edge involutions on blocks. That needs Π to respect edge involutions, which d240 established. All four (e, f) combinations occur, so four even products force all four signs equal. That step is correct.

**m = 3.**
- Identity at a: q = 0, so the a-fiber has cycle types in {1, 3}. A single 3-cycle would send each degree-two marked lift to a degree-three point, and 3 doesn't divide 2. Forced.
- V_a H_a = id gives V_a = H_a. Forced.
- "All four are transpositions": even involutions on three letters are trivial. All-trivial edge involutions give no 3-cycle. Correct, but the later argument doesn't need it. If V_a = id, both marks have singleton images and the argument below applies to either mark.
- Mirror orbits {3} and {1, 2}: V_a is the involution that swaps the two lifts of each interior mark (d240). Each mark's image set is one V_a-orbit, and the two orbits are disjoint, so one mark takes {3}. Forced.
- Star labels: S's lifts (NE SW) and (NW SE) both map to the fixed point 3, so all four star cells lie in block 3 (k ≥ 4 follows; harmless).
- Adjacent-parity exclusion: at E = S + (1, 0), cells NE and SE of S's star share the edge from S to E. So they lie in one upstairs cycle at E, of length L ≤ 3. If the quotient at that parity is the 3-cycle, then block(σ^j c) = σ̄^j block(c), with σ̄ fixed-point-free of order 3. Two cells of one upstairs cycle with equal labels force 3 | j < L ≤ 3, so j = 0. NE and SE both carry 3, so this is a contradiction. The argument covers every site type at E: convex is impossible since E has at least two cells. A smooth wall site gives L = 2, which isn't a multiple of 3. An interior site gives 2-cycles, also impossible. A reflex site fails on the repeated label. West, north and south neighbours work the same way. The note says "a reflex with three distinct block labels", which is narrower than needed but correct (Low 1).
- Diagonal parity: on three letters a 3-cycle is the whole fiber, so at most one quotient zero sits there. z ≤ 1, a contradiction. Sound.

**m = 4.**
- At a, q = 2 and 2q = m, so the type is (2, 2) and both marks have degree-two images. Each mark maps to one point because V_a fixes both 2-cycles setwise. Separation puts S over one and T over the other. Forced.
- Even involutions in S4 are {id} ∪ {double transpositions} = V4, closed under products, with no 3-cycle. Odd involutions in S4 are exactly transpositions. A product of two transpositions of type (2, 2) is disjoint, so V = (12), H = (34). Forced.
- S over (12): V swaps the labels across S's vertical edges, and H fixes 1 and 2 across the horizontal edges. So the east pair shares one label and the west pair shares the other. Correct.
- x-adjacent parity: the generators are H = (34) and V' (vertical edges of the other x-parity). A 3-cycle needs V' = (3 x) or (4 x) with x ∈ {1, 2}. Its support meets {1, 2} in exactly x. The neighbour on x's side carries two cells labelled x in one corner cycle. The same divisibility argument excludes it. The y-adjacent case for T over (34) is symmetric.
- Two identities among three off-classes against exactly one: contradiction.
- k-independence: no step uses k. This matches [fold-converse.md](../../../../qclass-closure/bbbb/fold-converse.md), paragraph "The only remaining outer degree is four", which gives the same argument.

### (ii) Sharp area bound

- z = 3: 3m ≤ 16 ⇒ m ≤ 5 = 5z/3. z ≥ 4: 4z + 4 ≤ 5z. So 3m ≤ 5z, and 3n = 3km ≤ 5kz ≤ 5r. Correct.
- k = 1: condition 1 on singleton blocks makes every off-class site a physical corner. Each cell has three off-class corners. There are at most r + 4 convex corners (one incidence each) and r reflex corners (three each), so 3n ≤ 4r + 4. With r ≥ 9 this gives 4r + 4 ≤ 5r. Correct.
- Nine reflexes (d217 claim 4, re-derived): each axial neighbour carries two edge-adjacent star cells. Two cells would be a smooth site and four an interior site, both regular off-class sites. A pinch is excluded by strict simplicity. So each axial neighbour is reflex. A shared axial neighbour needs T − S ∈ {(±2, 0), (0, ±2)}. That site then carries all four cells and is interior off-class, which is a contradiction. (±1, ±1) changes the parity class. So there are 8 distinct reflexes. The third cell at S's east neighbour is edge-adjacent to a star cell and gives a diagonal neighbour two edge-adjacent cells. That neighbour is off-class and reflex, of parity a + (1, 1), which differs from all eight axial parities. So r ≥ 9. Correct.
- Script: R22 gives 3n = 45 = 5r. The coefficient 5/3 is attained.

### (iii) Census-free threshold

- r ≤ 8 with k ≥ 2 and z ≥ 3 leaves (k, z) ∈ {(2, 3), (2, 4)}, so m ≤ 5 or 6 and n ≤ 12. k = 1 is excluded by r ≥ 9. Correct.
- Partner map π commutes with each edge involution E: E maps block B bijectively onto block E(B), so E(πc) is the other element of E(B), which is π(Ec). It also preserves wall-ness, since Ec = c iff E(πc) = πc. Correct.
- Grid argument: an E-step from column i to i ± 1 maps to an E-step of the same line parity. So δx = (i' − i) mod 2 is constant on the edge-connected cell graph. The cell graph is connected because the interior is connected. If δx = 0, the line of parity i + 1 is the image's east edge; if δx = 1, it's the west edge. So "east" maps uniformly to one horizontal sign, and the same holds vertically. By connectivity, π is the restriction of ρ = translation ∘ diag(±1, ±1). Complete.
- Involution: ρ² has positive signs and fixes every cell, so ρ² = id. A translation involution is trivial, so no boundedness argument is needed. ρ ≠ id because π has no fixed cell. So ρ is an axial reflection or a half-turn (Low 2).
- Parity: line parities are preserved, so ρ(X, Y) = (±X + t_x, ±Y + t_y) with t_x, t_y even. Lattice points keep their class, and the axis or centre sits on lattice lines. Script: every two-cell system found was parity-preserving.
- Disjoint orbits: block set of star(σS) = {block(πc)} = {block(c)} = block set of star(S). σS = T would violate condition 2, which survives refinement to Π (d240). σ is an involution, so σS = σT ⇒ S = T, and S = σT ⇒ T = σS. So the orbits are disjoint. Correct.
- (a) Four distinct same-class interior points: 16 > 12 ≥ n. Correct.
- (b) n = 12 forces (k, z, m) = (2, 4, 6). The three stars are 2 × 2 squares centred at parity-a points. Even differences put them on the coarse grid of 2 × 2 squares with centres in class a. They tile the room. A corner-only contact between two coarse squares would be a pinch, so their adjacency graph is connected: a straight or bent triomino, with r ∈ {0, 1} < 8. Normalization isn't used and isn't needed, because the contradiction comes from r. The half-turn about S falls in this case. Correct.
- (c) A half-turn has one fixed point, so σ is axial and the axis contains S and T. σ preserves int R and reverses plane orientation, so it reverses orientation of the Jordan curve ∂R. An orientation-reversing involution of S¹ has exactly two fixed points. A wall along the axis would give infinitely many, so it's impossible. L \ {p, p'} has two unbounded rays, outside the bounded room, and the open segment (p, p'), which contains S and so lies wholly in int R. Segment ST is interior, meets no corner, and is a legal path. That contradicts darkness, which the certificate theorem gives. Correct (Low 3).

## Findings

**High:** none.

**Medium:** none.

**Low**

1. "Its preimage at the adjacent site would be a reflex with three distinct block labels." (m = 3, and the same in m = 4.) The site needn't be assumed reflex. The clean statement: two cells in one upstairs corner cycle of length at most 3, over a fixed-point-free 3-cycle, carry distinct labels. This excludes smooth, interior and reflex sites at once. Repair: replace the sentence with that statement.
2. "A nonidentity involutive symmetry of this bounded room is an axial reflection or a half-turn." Boundedness isn't the reason. ρ² = id kills translations directly, and ρ ≠ id because π has no fixed cell. Repair: say so. The note also doesn't state that ρ fixes no cell, which is why the axis or centre lies on lattice lines. The conclusion is unaffected.
3. "Indeed reflection reverses orientation on the boundary circle and has exactly two fixed points there." Add "because σ preserves the interior". Note that this also rules out an axis along a wall, the case the brief asked about. In case (c), the half-turn is excluded only implicitly ("it must be axial"). Repair: add "a half-turn fixes one point".
4. "All four edge involutions are transpositions" (m = 3) is true but unused. The case V_a = id also works. Cosmetic.
5. "In both cases all four corner permutations are even, as the following fiber descriptions show." For m = 3 the identity at a is proved inside the bullet, so the sign claim depends on the bullet that follows it. That's an ordering issue, not a gap.
6. "Equality fills the entire room with three aligned 2-by-2 squares on one coarse grid." The note should say that equality forces z = 4, m = 6, and that edge connectivity uses strict simplicity (no point contacts). Both are implicit.

## Computation (script, with predictions in PREDICTION.md)

- **Stored FPDARK rows** (d242/full-d237.rows.tsv, 4 rows, all R22): only the II row (S = (−1, −2), T = (1, −4)) has two interior marks. For that row the canonical Π gives k = 3, m = 5, z = 3, q = 2, n = 15, r = 9. The quotient types are (1, 1, 3) at the three off-classes and (1, 2, 2) at a. Π is invariant under all four edge involutions. n = km, q = 2m − 2 − 2z, 2q ≤ m, kz ≤ r, z ≥ 3 and 3n ≤ 5r (45 vs 45) all hold. The marked points (3 4) and (0 2) are disjoint. The IW and WW rows have wall marks and fall outside the note's scope, so I didn't score them. At every parity, the stored pole permutation equals V_e H_f or H_f V_e.
- **Partner swap**, 20 hand-written rooms of at most 12 cells: I enumerated every two-cell block system invariant under the four edge involutions (closure of {0, x} for each x). There are 18 systems, in 2×2, 2×3, 2×4, 3×4, 2×6, 6×2, a 12-cell plus, and a U-shape. Each partner map commutes with all four edge involutions and equals a parity-preserving axial reflection or half-turn. Rooms with no lattice-line symmetry gave no system. These were the 3×3 square (half-turn through a cell centre), the bent triomino of 2 × 2 squares (only a diagonal symmetry), and T, S, L, plus5, U5, H7, staircase and asymmetric rooms.

## What I didn't check

- The certificate-implies-darkness theorem, canonical-partition invariance (d240), and Riemann–Hurwitz bookkeeping (q = 2m − 2 − 2z, 2q ≤ m, kz ≤ r). The brief treats these as given, and I found no conflict.
- The uniqueness claim at 22 walls, which the note leaves to d9.
- Any room beyond R22 with an FP certificate. The script checks are illustrations, not a census.
