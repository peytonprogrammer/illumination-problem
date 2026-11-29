# D251 review: fp-22-uniqueness.md (R22 is the unique normalized 22-wall FP room)

Referee: independent Opus review, 2026-11-28. Note reviewed: [snapshot-fp-22-uniqueness.md](snapshot-fp-22-uniqueness.md). Threshold proof taken as given: [snapshot-fp-sharp-area.md](snapshot-fp-sharp-area.md), reviewed SOUND in [d250](../d250-review-fp-sharp-area/review.md). Script: [check.py](check.py), output [check.log](check.log), under 0.1 CPU-second. Predictions: [PREDICTION.md](PREDICTION.md), all six confirmed.

## Verdicts

| Claim | Verdict |
|---|---|
| (i) k = z = 3 and m = 5 | **SOUND** (Low wording issues only) |
| (ii) Forced edge-involution structure | **SOUND** (Low: two one-line justifications missing) |
| (iii) Forced geometry and uniqueness | **SOUND WITH GAPS (fixable)**: one Medium, several Low |

The proof doesn't re-list area-15 rooms. It derives the room from one five-cell copy and two forced reflections, and that derivation is correct. I found no counterexample. The Medium gap is a justification that doesn't distinguish a reflection from an odd translation; the threshold proof's grid argument repairs it.

## Reading used

- "FP" in the theorem means "admits an FP certificate". The note works with the canonical partition Π, as in the threshold proof.
- A "mark's labels" means the block labels of its four star cells. A mark's image set is one orbit of the vertical edge involution at a on quotient points (d240).
- "Smooth wall site of the pair" (F and staircase paragraphs) means the endpoint of parity a of the unit edge shared by that pair's two cells in a copy. The literal reading ("the only smooth wall sites of the F pentomino") is false, see Low 5. The intended reading gives the verdict above.

## Step-by-step check

### (i) Reduction to k = z = 3, m in {4, 5}

- r = 9 from W = 2r + 4 = 22.
- **k = 1.** Off-class sites must be physical corners (no off-class transposition survives on singleton blocks). The eight axial neighbours of S and T are reflex and distinct (d217 claim 4, rechecked in d250). At E = S + (1, 0) the third cell is one of E's two eastern cells. It shares a side with a star cell across a vertical edge through E ± (0, 1). So S + (1, 1) or S + (1, −1) carries two side-adjacent cells, is off-class (parity a + (1, 1)), and so is reflex. The western neighbour gives a reflex at S + (−1, ±1). These two have the **same** parity a + (1, 1), so they're distinct by position (x differs by 2), not by parity (Low 1). Both differ in parity from all eight axial neighbours (parities a + (1, 0), a + (0, 1)). That gives 10 > 9 reflex corners. Correct.
- **k = 2.** An upstairs point of local degree 3 over B (exactly the reflex corners, at any parity, including a) maps to a point of local degree e with e · (ramification in Q → N) = 3 and ramification ≤ k = 2. So e = 3 and the ramification is 1. Conversely every upstairs point over a degree-3 quotient point has local degree divisible by 3, so it's a reflex corner, and k = 2 of them sit over each. So r = 2z exactly, which is even. Correct.
- **k ≥ 3.** z ≥ 3 and kz ≤ 9 force k = z = 3. Then q = 2m − 8 ≥ 0 and 2q ≤ m give m ∈ {4, 5}. Correct.
- **m = 4.** q = 0, so every pole permutation has type in {1, 3}, so all are even. At a: (3, 1) or identity. A marked lift has local degree 2, so its quotient image has degree dividing 2, which is 1. With (3, 1) both marks map to the one fixed label, contradicting separation. With identity, V_a H_a = id gives V_a = H_a. Even involutions of S4 lie in V4, which has no 3-cycle, but z = 3 needs one. So V_a = H_a is a transposition with orbits of sizes 2, 1, 1. Each mark's labels form one orbit (each quotient point is one label). Disjoint orbits force one mark onto a singleton, putting all four star cells in one block of size 3. Correct.

### (ii) The m = 5 structure

- At a: q = 2 degree-two points, all over a (condition 1 forbids them elsewhere), using four sheets. A 3-cycle can't fit in the remaining one. Type (2, 2, 1). Each off-class pole has at most one 3-cycle on five letters, and z = 3, so each has exactly one: type (3, 1, 1).
- V_a H_a = P_a has order 2, so V_a and H_a commute. Then V_a P_a V_a = P_a, so V_a permutes the cycles of P_a and fixes its unique fixed point. The same holds for H_a = V_a P_a. The note states the conclusion without this line (Low 2).
- A mark at the fixed label: its V_a-orbit is that point alone, so four cells in one block. Excluded.
- If V_a swapped the two 2-cycles, each mark's image set would be the full orbit of both, and the sets would coincide. So V_a preserves each cycle, and H_a = V_a P_a does too. On each pair exactly one of V_a, H_a swaps, since their product swaps. (The note uses the d240 orbit fact implicitly, Low 3.)
- If V_a = id, the pole V_a H_b equals H_b, an involution, not of type (3, 1, 1). Likewise for H_a. So V_a swaps one pair and H_a the other: both are single transpositions, V_a = (12), H_a = (34). The case V_a = (12)(34), H_a = id is the identity case and is excluded.
- All pole permutations are even, so all four edge involutions have the sign of (12), odd. An odd involution of five letters is a single transposition. Correct.
- The three off-class products are 3-cycles, so V_b meets (34) in one letter, H_b meets (12) in one letter, and V_b, H_b share one letter. Transitivity makes the label graph connected. The script lists all 100 choices of (V_b, H_b): those meeting the constraints and connected are paths and forks only.

### (iii) From the quotient to the geometry

- **Copies.** Each edge involution maps block i bijectively onto block j for its transposition (i j), and fixes the other blocks setwise (possibly moving cells inside them). Lifting the label tree from the three root cells gives three disjoint five-cell copies that partition the room. Cross-label side contacts are tree edges in one copy, as the note says. Correct.
- **Shapes.** The direction rule (an edge of colour V_e at column x goes west if x ≡ e, else east) fixes every copy from its root cell. Counting perpendicular incident pairs is correct. Path: all three internal pairs perpendicular, and the direction rule makes the path monotone (equivalently, a reversal would close a unit square). Fork: the center has two same-axis edges and one other. The note's F has the center carrying V_a, V_b, H_b. The other labelled fork (center carrying V_b, H_a, H_b) is its diagonal reflection, which the note's "up to reflection" covers but doesn't say (Low 4). In the path, V_a and H_a are forced to be the end edges, because they're the disjoint perpendicular pair.
- **Gluing at a mark.** At S over (12): V_a swaps across the vertical edges through S, and H_a = (34) fixes 1 and 2 across the horizontal edges. So NE, NW form the (12) edge of one copy, SE, SW of another. R22 confirms this: S's star reads 3 4 / 3 4 with V_a = (3 4), and T's reads 2 2 / 0 0 with H_a = (0 2).
- **Reflection claim.** True, but the stated reason is incomplete (Medium 1).
- **Two pairs share one copy.** Correct. A label-preserving placement of a non-collinear copy is unique, and one map can't be reflection in both a horizontal and a vertical line. With three copies, two distinct 2-subsets share exactly one copy, C0. S and T are C0's parity-a endpoints of its (12) and (34) shared edges. So the room is C0 ∪ ρ_S(C0) ∪ ρ_T(C0), determined by C0. That's a derivation, not a re-listing of rooms.
- **F exclusion.** With a = (0, 0), the note's F has V_a on x = 0 and H_a on y = 0. The marked sites are (0, 0) and (2, 0). Reflection of F in y = 0 meets F in (1, 0) and (1, −1). Verified. The diagonal-mirror labelling overlaps at the corresponding site (script).
- **Staircase.** Marked sites (1, 1) and (3, −1), reflections in y = 1 and x = 3. Union of 15 distinct cells, strictly simple, r = 9, W = 22. Canonical Π gives k = 3, m = 5 with separated marks, and the room equals R22 up to lattice symmetry. Verified.
- **Symmetries and normalization.** Only translations, axis sign changes and the diagonal swap are used. All preserve the problem (strictly simple orthogonal rooms, lattice marks, parity class up to relabelling). The construction has unit edges, so it's normalized. Exchange of marks is the WLOG choice of S over (12). The theorem line says "up to lattice symmetry" and leaves the exchange implicit (Low 6).

## Findings

**High:** none.

**Medium**

1. "The two copies are reflections across that wall: the labeled two-cell edge fixes the tangential orientation, and its images lie on opposite sides." The preceding paragraph only says copies differ "by translation and coordinate sign changes". A translation by (0, −1) also maps NE, NW to SE, SW, keeps the tangential orientation, and puts the images on the opposite side. So the stated reason doesn't exclude it. What's needed is the sign rule: the label-preserving map between two copies changes the sign of an axis exactly when corresponding cells differ in that coordinate's parity. That follows from the direction rule, and it's the same grid argument the threshold proof uses for the partner map. NE and SE differ in y parity, so the y-sign flips, and the map is the reflection in the line through S. The claim is true (proved by hand as above; on R22 the logged copies show the common copy (−2, −3), (−1, −4), (−1, −3), (0, −5), (0, −4) reflects to the other two in y = −2 and x = 1, which I checked by hand), so this is a repair, not a failure. The script's gluing check builds the reflection in, so it doesn't test this step. Repair: replace the sentence with "The label-preserving map between copies flips an axis exactly when corresponding cells differ in that coordinate's parity. NE and SE differ only in y parity, so the map is reflection in the horizontal line through the mark."

**Low**

1. "These are distinct from one another and from all eight axial neighbors by parity." The eastern and western diagonal reflexes both have parity a + (1, 1). They're distinct because their x-coordinates differ by 2. Parity separates them only from the axial neighbours. The note should also say "ten reflexes exceed r = 9".
2. "They fix its unique singleton label." Add: V_a commutes with P_a, so it permutes P_a's cycles and fixes its only fixed point. The same holds for H_a.
3. "Separation now requires the two marks to occupy different transposition cycles, so both involutions preserve each cycle." Cite the d240 fact that each mark's image set is one V_a-orbit. Otherwise "so" has no visible reason.
4. "Up to reflection, the sole remaining shape..." Two labelled forks satisfy the constraints: center carrying V_a, V_b, H_b, and center carrying V_b, H_a, H_b. They're exchanged by the diagonal reflection. Say so, since the F exclusion depends on where V_a and H_a sit.
5. "For the F pentomino the only smooth lattice wall sites are (0,0) and (2,0)." As written this is false: F has other smooth boundary points. The meaning is "the parity-a endpoints of the (12) and (34) shared edges". The note never states F's edge colouring (V_a on x = 0, H_a on y = 0 with a = (0, 0)). Repair: state the colouring and say "the two candidate mark sites".
6. The theorem line says "up to lattice symmetry" and omits "and exchange of the marks", which the brief's statement includes. It's harmless because the pair is unordered.
7. "No extra side contact can occur inside a copy" is used for the shapes, but the direction rule already forces them. Either argument works. No change needed.

## Verification

**By hand:** every step of (i) and (ii) above. That includes the k = 2 ramification count, the m = 4 exclusion, the commuting argument, and the exclusion of identity edge involutions. For (iii): the labelled-tree classification, the F colouring and overlap, the staircase colouring and mark sites, and the translation-versus-reflection issue (Medium 1).

**By script ([check.py](check.py), [check.log](check.log)):**
- R22 (d242 II row) data: k = 3, m = 5, z = 3, r = 9, W = 22, a = (1, 0). The four edge involutions on blocks are (0 2), (1 4), (1 2), (3 4), a path tree, with the two at a, (3 4) and (0 2), disjoint. S's star labels {3, 4} sit 3 4 / 3 4 (V_a swaps, H_a fixes). T's labels {0, 2} sit 2 2 / 0 0. The three copies are W staircases with no extra in-copy contacts.
- Gluings from quotient data: V_a = (12), H_a = (34), a = (0, 0), all 100 pairs (V_b, H_b) of transpositions, and all four root parities. Choices meeting the three 3-cycle constraints: 8 are disconnected and are dropped. 32 fork placements all overlap. 16 path placements all glue to a strictly simple room with k = 3, m = 5, r = 9 and separated marks, and all equal R22 up to lattice symmetry. This checks the note's derivation over labelled quotient data, not over rooms.
- The note's explicit F overlap and staircase room (equals R22).

**Not checked:** the certificate-implies-darkness theorem, d240 invariance of Π, Riemann–Hurwitz bookkeeping, d217 claim 4, and the threshold proof (all given). I didn't check cert-a's proof that R22 carries FP. I recomputed only that canonical Π on R22 has five blocks of three with separated marks. No room enumeration or census was run.
