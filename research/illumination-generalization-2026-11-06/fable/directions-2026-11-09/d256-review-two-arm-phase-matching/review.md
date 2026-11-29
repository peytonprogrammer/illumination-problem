# d256 review: two-arm phase matching

Reviewed note: `snapshot-two-arm-phase-matching.md` (frozen copy). Background read: `l1-minimal-ray.md`, `l1-flat-collapse.md`, `effective-chamber.md`, `l1-seam-parity.md`, and `README.md` in `.context/qclass-closure/bbbb/`.

| Claim | Verdict |
|---|---|
| 1. Match both traversals | SOUND |
| 2. The eight-reflex pair at all lengths | SOUND |
| 3. Mirror partners with an arbitrary far chamber | SOUND WITH GAPS (two Medium gaps, both about scope or exposition; no logical hole found) |

I found no High findings. The eight-reflex family is closed at every real L > 0, and the exact traces agree with the proof at all six lengths.

## How each statement was checked

- **By computation** (`tracer.py`, `tracer.log`): the room polygon, the prescribed slopes, the bounce counts, arrival at T, corner clearance, the far-wall hit (9+L, 5), and the endpoint failure at L = 15, k = 0.
- **By reading and hand algebra**: the phase conditions, the elimination, the tail inequality, the interval 1/8 < s < 5/8, the gate checks, the covering argument for k, the d124 transfer to a corner start, and the reflection identity at E.
- **Not checked**: d124's Fibonacci recurrence and its quadratic estimate. I took them as reviewed in d124. I didn't check that the axis meets a general symmetric far chamber in a single segment, and I didn't trace L = 47 (see finding 2-L2).

## Trace table

The tracer uses exact `Fraction` arithmetic on the 20-vertex polygon. The vertices are (−2,2), (−1,2), (−1,1), (1,1), (1,0), (9+L,0), (9+L,10), (0,10), (0,9), (−2,9), (−2,8), (−1,8), (−1,7), (1,7), (1,6), (1+L,6), (1+L,4), (0,4), (0,3), (−2,3). The ray launches from S = (0,2) toward +x with slope s = (3+8k)/(L+9). Each listed row uses the smallest admissible k; L = 101 also lists every other admissible k. Total runtime was 0.07 CPU-seconds.

| L | k | slope | bounces | reaches T | min distance to a corner | far-wall hit |
|---|---|---|---:|---|---:|---|
| 1 | 0 | 3/10 | 1 | yes | 0.670 | (10,5) |
| 7 | 0 | 3/16 | 1 | yes | 0.491 | (16,5) |
| 8 | 0 | 3/17 | 1 | yes | 0.405 | (17,5) |
| 20 | 1 | 11/29 | 5 | yes | 0.580 | (29,5) |
| 101 | 2 | 19/110 | 9 | yes | 0.376 | (110,5) |
| 101 | 3 to 8 | 27/110 to 67/110 | 13 to 33 | yes (all six) | 0.334 or more | (110,5) |
| **15** (adversarial) | 0 | 1/8 | 0 | **no: hits corner (16,4)** | 0 | none |
| 15 | 1 | 11/24 | 5 | yes | 0.492 | (24,5) |

**Why L = 15.** It's the first length where the k = 0 slope 3/(L+9) lands exactly on the endpoint s = 1/8. The formula then gives u = 5 − 8s = 4, which is the reflex mouth corner (1+L, 4). If the note's "open interval" restriction or its spacing argument were wrong, the trace would show it here. The k = 0 path is blocked at (16,4), as predicted. The interior solution k = 1 lights the pair. This confirms that the endpoints really are bad, and that the proof needs the strict interval and the spacing argument.

The bounce count is 4k + 1: one far-wall reflection plus 2k reflections in each arm. Every successful trace hits the far wall at height 5, as the note claims.

## Claim 1: Match both traversals (SOUND)

I rederived the conditions from the reflected-phase convention. Inside a strip of width w, the phase φ = ±y mod 2w increases at rate s per unit of horizontal travel, whatever the horizontal direction is. So the two traversals give u ≡ A + Ls and B ≡ u + c + Ls (mod 2w). One reflection on the far vertical wall keeps the vertical velocity, so the chamber passage climbs by 2ds. This gives c = 2ds − (b−a) in upper-floor coordinates. Subtracting the two congruences gives 2u ≡ A + B − c (mod 2w), which is the stated u ≡ (A+B−c)/2 (mod w). Conversely, if u satisfies this congruence and u ≡ A + Ls, then B − c − u ≡ u − A ≡ Ls, so the second equation follows. The tail step is correct: g(s) = Ls + f(s) is continuous with g(s₊) − g(s₋) ≥ Lδ − |f(s₊) − f(s₋)| ≥ 2w, so g hits a multiple of 2w on the closed interval.

Corner avoidance in the arms holds because a straight horizontal arm has corners only at its two ends. Strict mouth hits rule out a bounce at an end.

- **1-L1 (Low).** Target: "The exact conditions for this passage are". The conditions are exact only if the chamber is empty over the vertical range [a+u, b+u+c]. "The opposite wall spans both mouths" gives this for the far wall. The note should also say that the chamber's horizontal walls lie outside [a, b+w]. Repair: add "and the chamber's vertical extent contains [a, b+w]".
- **1-L2 (Low).** Target: "with b ≥ a+w". At b = a+w the two mouths share the endpoint (1+L, a+w), and the separating near wall has zero length. That room is not strictly simple. Repair: require b > a+w.

## Claim 2: The eight-reflex pair at all lengths (SOUND)

**Geometry against `l1-minimal-ray.md`.** The band table there gives arms (0,4) and (6,10) on x ∈ (1, 1+L), and the chamber (0,10) on x ∈ (1+L, 9+L). So w = 4, a = 0, b = 6, and the chamber depth is d = 8. The far wall x = 9+L comes from the last band of that table. The L = 1 chord recorded there hits the wall at (10,5) with slope 3/10, which matches k = 0 here. The polygon has 20 vertices, so it has 8 reflex corners. S and T are interior: on x = 0 the wall segments are y ∈ [3,4] and y ∈ [9,10].

**Algebra.** A = 2+s and B = 2−s match direct legs from S and to T. The leg to T arrives up-left, and its reversed velocity defines B with an upward sign. Then c = 16s − 6, u = 5 − 8s, and u + c = 8s − 1. Both lie in (0,4) exactly when 1/8 < s < 5/8. The other representatives u = 5 − 8s ± 4 give empty intervals, so no admissible slope is missed. The gate at x = 1 is (1,4) for the lower arm and (7,10) for the upper arm. The heights 2+s and 8−s clear them for s < 1. The winding condition Ls ≡ u − A (mod 8) reduces to (L+9)s − 3 ∈ 8ℤ.

**Lengths.** For k = 0, the slope s = 3/(L+9) is admissible exactly when L < 15, so "0 < L ≤ 7" is conservative but correct. For L > 7, the spacing 8/(L+9) is below 1/2. An open interval of length 1/2 then contains a term of any arithmetic progression with that spacing, and positive slopes force k ≥ 0. At L = 7 the spacing equals 1/2, but k = 0 already covers that length.

**Corners.** The arm walls have corners only at x = 1 and x = 1+L. Every height at those abscissas is strictly inside the open mouth, so no rational slope can reach a lattice corner inside an arm. The chamber passage runs from height u > 0 to 5 + 8s < 10. It doesn't touch the floor, the ceiling, the mouth-separating wall x = 1+L (y ∈ [4,6]), or the corners (9+L, 0) and (9+L, 10). The traces confirm a clearance of at least 0.33 in every case.

- **2-L1 (Low).** Target: "Hence some integer k works." This is correct, but the note doesn't discuss endpoint solutions, which do exist. At L = 15, k = 0 gives s = 1/8, so u = 4, and the ray hits the reflex corner (16,4) (computed). At the other endpoint, s = 5/8 (for example L = 47, k = 4), the formulas give u = 0 and u + c = 4. Those are the physical heights 0 and 10 at x = 1+L. Both are smooth points, because the floor y = 0 and the ceiling y = 10 continue flush into the chamber. So I expect this endpoint path to be legal: it bounces on the floor and ceiling at the mouth line. This is a hand computation and a guess about legality, not traced, because the length budget was used. Either way, no endpoint solution is ever needed: the strict spacing bound always leaves an interior solution. Repair: add one sentence saying that s = 1/8 hits the corner (1+L, 4) and that the interior solution always exists. Optionally note that "precisely when 1/8 < s < 5/8" is the condition for strict mouth hits, not for legality.
- **2-L2 (Low).** Target: "This proves lighting for every real L > 0". For non-integer L the room isn't a lattice room. The billiard statement is still correct, so this is only a framing point.

## Claim 3: Mirror partners with an arbitrary far chamber (SOUND WITH GAPS)

**Reflection at E (verified by reading and algebra).** Let σ(x,y) = (x, 2y₀ − y). Then Dσ(vₓ, v_y) = (vₓ, −v_y), so −Dσ(v) = (−vₓ, v_y). That's the specular reflection in a vertical wall. E is a smooth point of the full room, so a path that reaches E and continues with σ of its reversed prefix is one legal billiard path. The second half is legal because σ is a symmetry of the room. The developed slope lies in (0,1), so vₓ ≠ 0 and the arrival is transverse.

**Seam contacts.** A reflection at an interior seam point unfolds to a straight crossing of the axis through an interior point of the full room. The seam's endpoints are lattice corners of the half-room. The d124 stability interval excludes every grid vertex within horizontal travel T on both legs, and the arm contains no corners away from its mouths. So no earlier contact touches a seam endpoint, and the unfolding is legal. If the prefix crosses the axis an odd number of times, it ends at σE = E. The note handles this correctly.

**d124 at a corner start (verified by reading).** d124 proves that P_k fills the entire square set of the four-copy surface, so the portal bound holds from every starting square. A convex lattice corner has one physical incident square. Exactly one of its four copies has the inward direction developed as (+,+). The no-contact statement "no lattice contacts at positive integer abscissas" uses only the fact that the start is a lattice point. The threshold step (L + a + b)/(2T²) > 2w for L ≥ 4wT² transfers unchanged.

- **3-M1 (Medium).** Target: "Assume the cut has a lattice endpoint E in D on a smooth vertical wall of the full room. ... Use coordinates on an adapted lattice grid for these hypotheses." A reflection that preserves ℤ² needs only 2y₀ ∈ ℤ, so a half-integer axis is a common case. There, E is not a lattice point. Using an "adapted" grid then means refining y by 2, which doubles w and the areas, enlarges m, and changes the units of L. The note doesn't say whether the lemma covers half-integer axes, or in which units the threshold is stated. Repair: state the lemma for integer y₀. Separately, for 2y₀ odd, scale y by 2 (axis scaling preserves billiard paths) and give the threshold with w′ = 2w and m′ = 8 max(area).
- **3-M2 (Medium).** Target: "To see the endpoint extension of d124, launch its backward ray from E through the unique inward quadrant." The extension is correct by my reading, but the note asserts it in five sentences and d124 never treats boundary starts. Two points the note should state outright: (1) the time-zero contact at E isn't counted, and (2) the chosen square is a square of the sealed chamber D, whose boundary includes the seam as a mirror. Without these, a later reader can't tell whether the inward-quadrant ray might be read as starting on the seam wall. Repair: add these two sentences and cite d124's sentence "Every square is in P_(3(M−1))".
- **3-L1 (Low).** Target: "Assume this half consists of a fixed near chamber A, one straight horizontal arm of width w and length L, and a fixed far chamber D." The hypothesis that the assembled half-room is strictly simple is implicit. A reflex corner of the full room lying on the axis would put a degenerate vertex on the seam. The phrase "Sealing the mouths must give strictly simple lattice chambers" covers D, and with it this case, but stating it for the joined half-room would match d124's hypothesis wording.
- **3-L2 (Low).** Target: "Cut the room on the symmetry axis". The argument doesn't need the axis section to be a single segment. Several seam segments work the same way, because all their endpoints are half-room corners that the legs avoid. Guess: for a simply connected symmetric room the section is a single segment anyway. I didn't check this.

## Summary for the payoff

The eight-reflex claim has no hole. Claim 2 is sound for every real L > 0, and computation and algebra agree. Claim 1, the template for sibling families, is sound. Its alignment test still needs regular end legs at the chosen slope, as the note itself says. Claim 3 is a correct composition of reviewed d124 and seam-end results. Its gaps concern which lattice the hypotheses use, and an under-explained boundary start, not the logic.

Prediction check against `PREDICTION.md`: V1 held (claim 2 SOUND, all five prescribed traces lit). V2 held (claim 3 SOUND WITH GAPS).
