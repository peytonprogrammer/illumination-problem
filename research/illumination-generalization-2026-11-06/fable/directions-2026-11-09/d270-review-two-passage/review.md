SOUND WITH GAPS

# D270: review of perpendicular-passage-arbitrary-marks.md

Date: 2026-11-30. Reviewer: independent referee.

- Snapshot: `snapshot-perpendicular-passage-arbitrary-marks.md`, SHA-1 `8f4b2c93e73e831bf95006330ec9359aeb7a61c0`. At launch the live copy matched it byte for byte.
- Clarification: the live note `qclass-closure/bbbb/perpendicular-passage-arbitrary-marks.md`, SHA-1 `b7fe0aef26e3...`, section "2026-11-30 clarification for d270: which cylinders move". The transfer checklist is out of scope. I didn't edit either file.
- Sources: Wright, arXiv 1302.4108v2 (the latest arXiv version), and Filip, arXiv 1311.2350. I read both with `pdftotext`. Verbatim excerpts are in `citations.log`.
- Script: `replay_center_path.py`, logs `replay_center_path.log` (n = 2, 4, 6, 0.07 s) and `replay_center_path_n36.log` (n = 36, 7 s). Exact Fractions. No searches.

## Verdicts

| Part | Verdict |
| --- | --- |
| Snapshot, uniform neighborhood theorem | **Sound with gaps.** No mathematical error found. It's conditional on the axial finite-flat theorem, as the note says. |
| Snapshot, explicit path for a = 1/n, b = 1/n² | **Sound.** Exact replay confirms every stated fact for n = 2, 4, 6, 36. |
| Clarification (check 2 addition) | **Sound.** It closes snapshot gaps 2 and 3 below. Its sequential check is a valid second proof of the continuation. |

The main risk you named, coupled stretches inside one parallel class, doesn't occur. The two passages are perpendicular, so their cylinders are never in the same class. Within each direction, transcendental width ratios at the seed keep outside cylinders out of the passage classes (Wright, Theorem 7.1). The finite-flat theorem is what lets you pick such a seed.

## Gaps in the snapshot

1. **Medium. Uniformity step ("Get uniformity at the original lengths"). External dependency.** The step needs global finiteness of dark flats on a cell, including near the face. Only the o-minimal argument of `parametric-orbits.md` §3 supplies that. That theorem rests on marked EMM (no published proof, d268) and on reviews d132, d267, d268 with low residual gaps. The note discloses this. The result is conditional. It isn't a flaw in this proof.
2. **Low. Cylinder step, paragraph "Assume for now".** The transcendence hypothesis is introduced here and discharged only in the last section. The logic is correct, but the reader has to connect the two. The clarification fixes this.
3. **Low. Same paragraph, sentence "A cylinder crossing a passage end ...".** The wording is unclear. The real reason is simpler: each passage band ends at a mouth, and that mouth is a saddle connection between two reflex lips. So every passage cylinder lies inside the band. The clarification's table and labeling make this explicit.
4. **Low. Citation precision, paragraph "Wright's Lemma 4.11".** In arXiv v2, Theorem 1.1 covers only the set of all horizontal cylinders. The class version used here is Lemma 4.11, for a horizontally periodic surface. The seed's cover qualifies, because every horizontal and vertical leaf of an axial room is closed or a saddle connection. The stretch uses i·η_C. That's legitimate because T(M) is complex linear, and Wright's proof of Theorem 1.1 ends with "adding η_C or iη_C". The note's citations (Theorems 1.8, 7.1, Lemma 4.11, Filip Remark 1.7) are accurate. I expect the published Geom. Topol. version states Theorem 1.1 for M-parallel classes, but I didn't fetch it. Treat that as a guess.
5. **Low. Optical step, "Choose lengths that light the pair". Missing prior-work citation.** `perpendicular-bridges.md` already proves that outer-chamber pairs are lit for all large H and K at fixed widths. The snapshot's version is easier, because it picks the lengths after the slope, so there are no joint phase-matching asymptotics. Cite the earlier note anyway.
6. **Low. Scope paragraph ("Scope beyond the squares").** I didn't verify it. It relies on an unstated hypothesis: in each passage's transverse band, the passage must be the only run in that direction. That holds in the named room (x in (2,3) meets only P, and y in (2,3) meets only Q). It can fail in other chains. The clarification's table states it for the named room only.

## Check 1: the finite-flat step

- **From a sequence to a flat.** There are finitely many order cells. Pass to one cell C containing infinitely many dark z_n. The theorem says that dark ∩ C is a finite union of sets C ∩ L_i with L_i affine. So some L contains infinitely many distinct z_n, and dim L ≥ 1. L is closed, so it contains the limit z_0. Correct.
- **Points near the face, inside the stratum.** C is convex and relatively open, z_1 ∈ C, and z_0 ∈ cl(C). So the half-open segment (z_0, z_1] lies in C ∩ L. Every z(t) with t > 0 is a valid configuration of the same type, with distinct interior marks. The limit z_0 leaves the stratum, but the proof uses it only as an endpoint. Nothing is evaluated at t = 0. Correct.
- **Why global finiteness is essential.** Local linearity alone allows infinitely many flats to accumulate at the face, each with a single dark point. The o-minimal argument excludes that (d132 accepted it). This is the load-bearing external input (gap 1).
- **Marks.** Marks are coordinates of the flat. They move affinely along the segment and may tend to a corner or to each other as t goes to 0. Cell membership keeps them interior and distinct for t > 0.
- **Named model.** Both endpoints have L = K = 1, squares of side 2, and centered passages. These are affine conditions, so they hold along the segment. The widths are t·a_1 and t·b_1. The four ratios a/2, a/5, b/2, b/5 are transcendental for all but countably many t. Correct. No lattice-to-real passage is involved, because the theorem is stated for real configurations.

## Check 2: the cylinder deformation step

**Theorems used.**

- Wright 1302.4108v2, Lemma 4.11: on a horizontally periodic surface M ∈ M, for an M-parallel class C, u_t^C(M) stays in M, so η_C ∈ T_M(M).
- Theorem 7.1: k(M) = Q[c_2/c_1, ..., c_r/c_1] for any one class.
- Theorem 1.8: k(M) is a number field.
- Filip Remark 1.7: M = M_0 ⊔ M_1, where M_1 is a proper closed invariant lower-dimensional locus.

All quotes are in `citations.log`.

**The surface.** The labeled branched double cover of `compactness-real-pairs.md` (d265: sound) makes every corner lift and every endpoint lift a genuine zero. So unmarked EMM and Wright apply directly. This step doesn't need marked EMM.

**Passages are unions of classes.** The transverse cores over P have circumference 2a or 4a. The vertical cylinders elsewhere have circumference 2h or 4h, with h = 2 or 4 + K. The same pattern holds for Q, with b and w = 2 or 4 + L. I checked the run table against the room. If a P cylinder were M-parallel to an outside cylinder, then (a/h)·{1/2, 1, 2} would lie in k(M), which is algebraic. That contradicts transcendence. Several classes over one passage are allowed. Summing their stretches with equal fractional rate stretches the passage uniformly and moves interior marks proportionally. Correct.

**Independence.** P cores are vertical and Q cores are horizontal, so the two passages never share a class. The P stretch changes only x on the preimage of P, and the Q stretch changes only y on the preimage of Q. The clarification's relative periods (lip to lip along a longitudinal wall) give the matrix diag(L, K), with determinant LK > 0. Correct.

**One branch.** The seed has dense orbit in its own M. So it isn't in Filip's M_1, and M is a single linear branch at the seed. Both tangent vectors lie in that branch. Correct.

**Global continuation.** The family (L, K) ↦ cover is affine in one fixed marking. The weak order of all coordinates doesn't change as L and K grow, so one triangulation works throughout. The preimage of M is closed, and near each point it's a finite union of affine pieces. It contains an open set near the seed. So it's open and closed in the connected quadrant. Correct.

**The clarification's sequential check.** I checked it separately. Stretch Q at L = 1 to K'. Its orbit closure M' is contained in M. For all but countably many K', a/(4 + K') is transcendental. a/2 and b/5 are unchanged. So the P cylinders again form complete classes in M', and stretching P reaches every L'. Closedness of M supplies the countably many omitted K'. This argument never assumes that the class partition stays constant as the lengths vary. Correct.

**Observation, not a gap.** The seed exclusion alone shows more than the note states. In the named room with L = K = 1, every distinct interior pair is lit whenever a and b are both transcendental, at any size below 2. The proof uses only EMM, Wright, and the double cover, not marked EMM. The finite-flat theorem is needed only to move from arbitrary widths near the face to transcendental ones.

## Check 3: real room and legal path

- **The deformed surface is a room cover.** Stretching every lift of the passage cylinders by the same factor commutes with the axis reflections of the four-copy unfolding. The result is the labeled cover of the room with the new lengths and transported marks. Labels follow by continuity. Darkness of the labeled surface means no source-to-target saddle connection, which is physical darkness (`compactness-real-pairs.md` step 3).
- **Optical match.** The open slope interval comes from the rigid middle chamber. The countable exclusions (rational slopes, and lines through corners and lips) leave a generic s. Minimality of the doubled-square flow gives a first strict mouth hit from S, and a backward one from T. The triangle-wave fold has period 2a. Any target phase and sign is reached at some travel sL, and you can add periods. The same holds for K/s with period 2b. Exits are interior to the mouth, so no transverse reflection lands on a passage corner.
- **Marks in passages, on seams, or in the middle chamber.** I checked every block case: same rectangle, adjacent pair, middle traversed, terminal passage, and seam. Each case either uses a chord or has a nonzero-travel matching equation with a free sign. The shortest-block rule avoids the zero-travel case. Correct.

## Check 4: explicit path replay

`replay_center_path.py` builds the 20-vertex named room. It asserts that every edge is axial and alternates with its neighbors, that nonadjacent closed edges are disjoint, that the orientation is counterclockwise, and that S and T are interior. It then traces the ray from S = (1,1) with direction (1, 3n²). A ray that reaches any vertex dies.

| n | a | b | Reflections (claimed 3n³+3n²+1) | Per region (sq1, P, sq2, Q, sq3) | Q mouth crossings | Lip clearance at Q |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 1/2 | 1/4 | 37 = 37 | 6, 24, 6, 1, 0 | x = 49/12 = 4+w both | 1/24 = w/2 |
| 4 | 1/4 | 1/16 | 241 = 241 | 24, 192, 24, 1, 0 | x = 193/48 | 1/96 |
| 6 | 1/6 | 1/36 | 757 = 757 | 54, 648, 54, 1, 0 | x = 433/108 | 1/216 |
| 36 | 1/36 | 1/1296 | 143857 = 143857 | 1944, 139968, 1944, 1, 0 | x = 15553/3888 | 1/7776 |

All P crossings are at y = 1, centered. The single Q reflection is at (4 + 3w/2, 5/2), halfway up, as claimed. Every ray reaches T = (4,4) with no vertex contact. n = 36 = 6² is the first member (c = 6) of the earlier failure sequence a = 1/c⁴, b = 1/c⁸ in `perpendicular-passage-rounding.md`, so the replay confirms the covering claim there. Hand check for general even n: 3n² ≡ 0 (mod 4) gives the centered upward entry. s/(2a) = 3n³/2 is an integer, so the ray exits P unchanged. The roof visit at x = 4 + w has index k = 3n²/4. The previous visit, at 4 − 3w, lies outside the open interval (4 − 3w/2, 4 + 3w/2).

## Check 5: prior work

- No earlier note in BB or D proves or refutes this lemma. `compactness-induction.md` lists "general chambers, marks, and relative rates" as open for this face. `perpendicular-passage-rounding.md` gives only an itinerary-specific obstruction, and the explicit path here bypasses it with an odd Q reflection count.
- `perpendicular-bridges.md` proves the large-length optical step for outer-chamber marks (gap 5).
- `accumulation.md` and `component-ends.md` use transcendental parameters and run-width separation in a related way, but not Wright's class stretch on a passage.
- The approach, stretching an isolated passage band inside the seed's orbit closure, is new in this repository as far as I found.

## Transfer caveat

The argument depends on each passage band containing no other run in its direction. It also needs a seed where every passage-to-outsider ratio is transcendental. For mask 8052 or larger rooms, both conditions must be checked cell by cell, as the live checklist says. I made no determination for 8052.
