Advances: L1 (effective degree bound), one-slit control.

**Prediction before replay.** For every integer `L ≥ 3` and all integral `x,x′`, a legal chord joins `(x,−1)` to `(x′,1)` on the opposite sheet.
**Kill criterion.** Stop if the construction needs a separate clearance inequality at each slit crossing.

## A chord with exactly one sheet change

Take two copies of the square torus of side `L`. Cut each along `[0,1] × {0}` and glue opposite banks crosswise. The two slit endpoints are forbidden. Represent the initial and target abscissas by `x,x′ ∈ {0,…,L−1}`.

Let `c` be the first multiple of `L` at or to the right of `x`. Choose the unique `X ≡ x′ (mod L)` in `[c+1,c+L]`. Put `P = X−x`. The interval from `x` to `X` contains exactly one full unit column whose left edge is a multiple of `L`, namely `[c,c+1]`. This choice also works when the marks have the same abscissa.

In the developed plane, use the following line for `0 ≤ t ≤ 1`.

    x(t) = x + Pt
    y(t) = LPt + b(t),       b(t) = −1 + (2−L)t

The endpoint has height `1−L+LP ≡ 1 (mod L)`. The single clearance inequality is `−L < b(t) < 0` on the whole segment. Both endpoint values, `−1` and `1−L`, lie strictly in that interval.

At abscissa `x+j`, the height therefore lies strictly between `(j−1)L` and `jL`. Across the next unit column, the line crosses exactly one horizontal seam, at height `jL`, strictly inside the column. No crossing occurs at an integral abscissa. Only the crossing in `(c,c+1)` lies on the slit, so the chord changes sheets exactly once and arrives at the specified target. This proves the prediction for every `L ≥ 3`.

## Exact replay

From this directory, run `python3 check_commuting_moves.py`. The tracer uses rational event times at fundamental-square edges and applies the physical slit gluing. It uses one prescribed displacement per ordered pair. Two vertical controls per room aim at the forbidden endpoints.

| L | Ordered pairs lit | Sheet changes | Horizontal seams crossed | Endpoint controls rejected |
|---|---:|---:|---:|---:|
| 3 | 9/9 | 9 | 27 | 2/2 |
| 4 | 16/16 | 16 | 64 | 2/2 |
| 5 | 25/25 | 25 | 125 | 2/2 |

## Next lemma and first room

**Desired L1 lemma, open.** Normalize each marked strictly simple orthogonal lattice room on its coarsest axis-aligned grid containing the corners and both marks. On its four-copy unfolding, let `d` count unit squares and let `s` count squares moved by the commutator of the horizontal and vertical square moves. Seek an explicit computable `f` such that `s ≤ 24` and `d > f(s)` imply that the specified distinct interior marks are lit. Each reflex gives one 3-cycle in the commutator, so `s = 3r`. A room witness must also avoid physical convex corners. They unfold to regular points.

The slit control has two branch points of angle 4π. The proof prescribes which gluing the straight chord uses. The outstanding step is to retain that control at a reflex of angle 6π on the unfolding.

**First room to test.** Use the six-wall L formed by `[0,4] × [0,2]` and `[0,2] × [0,4]`, with interior marks `(1,3)` and `(3,1)`. Their direct segment hits the reflex at `(2,2)`. This is the smallest one-reflex lattice room by area with a nondirect interior pair: each arm needs thickness at least two and must extend at least two units past the notch. The central rectangle and the two arms therefore contribute at least four squares each. Here `d = 48` and `s = 3`. Theorem S already gives lighting. The proposed test asks whether one global clearance inequality selects a legal chord through the actual room gluings.

## The 12-cell L and two dark controls

**Prediction before replay.** The ray with displacement `(2,−4)` reaches the target after one floor reflection. One parity inequality clears every developed corner.
**Stop criteria.** Stop if this ray requires clearance tests for individual crossings, or if the dark controls exclude the growth allowed by permutation stability.

Reflect the target `(3,1)` in the floor. The segment to its image `(3,−1)` has equation `2x+y=5`. Every physical corner has even coordinates. Every wall reflection preserves the even grid, so every developed corner `(i,j)` satisfies `|2i+j−5| ≥ 1`. This gives perpendicular clearance at least `1/√5` from all corners at once.

To check the destination sheet, fold this line at the floor. Its physical graph is `y=|5−2x|` for `1 ≤ x ≤ 3`. Before `x=2` it lies in the upright arm. At `x=2` it enters the lower arm at height 1. From there it stays below height 2, reflects at `(5/2,0)`, and ends at `(3,1)`.

**Exact replay.** The d212 integer tracer visits the successive horizontal levels at `(1,3), (3/2,2), (2,1), (5/2,0), (3,1)`. It reaches the target after one floor reflection. Reproduce the replay and both room-data counts with `python3 -B check_commuting_l.py`. Only the L enters the tracer. [Replay and counts](check_commuting_l.py)

### Lower bounds from the two dark rooms

Both marked rooms have grid pitch one on both axes. Count a reflex wherever exactly three cells meet. In the four-copy unfolding, that corner has angle 6π and gives one commutator cycle of length three. Each remaining lift is regular and contributes zero to the support. The single-commutator convention therefore uses `s=3r` and `d=4·area`. [Room data](../d8-perturbation-test/rooms.json) · [Darkness and degree conventions in d217](../d217-review-dark-implies-fold/review.md)

| Room | Area | Reflexes | Degree over the period-two torus | (s, d) over the unit torus |
|---|---:|---:|---:|---:|
| R22-base | 15 | 9 | 15 | (27, 60) |
| R34-base | 19 | 15 | 19 | (45, 76) |

The period-two torus has area four. On this base the three nonzero parity sites each carry three reflexes for R22, or five for R34. Their separate local permutations have supports 9 each or 15 each. Composing with the degree-four map to the unit torus puts all branching over one point.

An all-support version of the proposed lemma must satisfy `f(27) ≥ 60` and `f(45) ≥ 76`. Both controls lie outside the proposed range `s ≤ 24`. Even a linear function, for example `3s`, meets both lower bounds. These two points supply no asymptotic lower bound.

### What the stability rate measures

Write `δ=s/d`. For the two-generator commutator, Becker and Mosheiff prove a normalized Hamming repair cost at most `C δ^(1/Q)`, for absolute constants `C` and finite `Q`. Equivalently the repair changes at most `C d (s/d)^(1/Q)` generator entries. Their Theorem 1.17 gives a lower bound of two on the optimal polynomial stability degree for rank two. The exponent `1/2` is not their proved upper repair rate. [Becker and Mosheiff, Theorems 1.16–1.17 and Proposition 4.30](https://arxiv.org/pdf/1811.00578)

Neither stop criterion fires. The stability rate controls the number of repaired entries. Applying it to illumination still requires a straight chord between the specified marks that respects the original gluings.

## Short coset vectors and pinned starts: route closed

**Prediction before calculation.** Translating a chord averages its defect encounters. Fixing both marks can force it to cross an edited edge even when the average is below one. All checks below are by hand.

### What the counting lemma proves

Let the commuting repair act on an orbit O of size m. The stabilizer Λ of a square has index m in ℤ². The target-square condition is a coset u+Λ if the target belongs to O. Otherwise the displacement set is empty. An index equal to the full degree d requires a transitive repair. For lattice marks, fix compatible incident sectors and the endpoint convention. Interpret the cell translation with those offsets.

Choose a shortest coset representative in the ℓ¹ norm. Fix its geometric cutting word, resolving regular vertex crossings in a consistent sector. Write R for its number of generator letters; count the actual letters if endpoint conventions change the count. For letter i, let Eᵢ contain the squares where that signed generator differs between the repaired and original actions. Let Pᵢ be the repaired prefix before that letter. A sufficient test at the specified start square A is

    A ∉ ⋃ᵢ Pᵢ⁻¹(Eᵢ).

If the developed line also clears every forbidden physical corner and reaches the compatible target sector, induction on prefixes transfers the chord. For a uniformly translated start in O, the expected number of edited steps is exactly Σᵢ |Eᵢ ∩ O|/m. Each prefix permutes O. A sum below one guarantees some good translate, translating the target with the source. Even the shortest coset representative gives no such guarantee at A. Also, s counts commutator failures; it need not count the repaired edges. For fixed endpoints, a valid averaging substitute would require a distribution on compatible chords for that pair with expected encounters below one.

**Exact failure of the pinned inference.** Use the preceding one-slit control at L=5 and undo its slit gluing. Take S=(0,−1) and T=(1,1) on sheet zero. The repaired orbit has size 25 and Λ=5ℤ². Its unique shortest displacement is (1,2), of ℓ¹ length 3. The original cover has d=50 and s=4 (one transposition at each slit endpoint). Both 3·4/50 and 3·4/25 are below one. The line 2x−y=1 avoids every developed slit endpoint: their residues on the left are 0 and 2 modulo 5. Nevertheless it crosses the open slit at (1/2,0) and ends on sheet one. This refutes transfer of the selected chord. It makes no darkness claim about the pair. The same averaging error occurs on a single transitive orbit: a translated one-step path can start on the unique flagged square, even when its mean encounter count is 1/m.

### Dark controls and thin corridors

R22 has 27²=729>60. R34-base has 45²=2,025>76. Both fail the proposed degree-only threshold d>s². Those comparisons alone say nothing about shortest vectors in a particular repaired orbit.

D57 Lemma U bounds the number of physical reflections below by 2√(D h/(H w))−2, with D the source distance to the strip. It does not identify the stabilizer of a commuting repair. Two separate geometric arguments give the relevant checks. [Lemma U](../d57-witness-mining-r3/README.md)

* **Skew is unavoidable for a transitive sparse repair in bounded height.** In a room of normalized height H, every cycle of the original vertical square move has length at most 2H. It runs up and down one physical column component. Fewer than d/(2H) changed vertical entries leave one entire cycle untouched. In a transitive commuting action all vertical cycles have the same length k, so k≤2H. The quotient by the vertical cycles is a horizontal cycle of size d/k. A coset halfway around it needs at least ⌊d/(2k)⌋ horizontal steps. This proves a linear worst-coset radius when H is fixed. It does not assign that worst coset to a particular pair.
* **A named d57 pair already rules out physical square-root travel.** In the door-122 tab family set its relative tab width to 1/M. Normalize the x-gaps to (2M,2,2M), the y-gaps to (2,2,2), and keep the recorded midpoint marks. They become (M,3) and (2M+1,1). Both grid pitches are one. The three row areas are 4, 8M+4 and 4M. Thus d=48M+32, s=9, H=6. Every genuine chord has horizontal travel at least M+1, irrespective of the repair or chosen lifts. A repaired shortcut of order √d cannot transfer here for large M. This argument alone does not exclude the weaker length threshold d/9. [Named d57 placements](../d57-witness-mining-r3/degen.py)
* **The weaker threshold can fail for every physical chord.** On d57's Ferrers mask 4991 take top-to-bottom widths (2,3,5,M), heights (2,1,1,2), and marks (1,5), (M−1,1). These occupy its named top and bottom-right cells. Here d=8M+48 and s=9. Every chord has horizontal travel at least M−2. Hence 9R≥d for M≥66 when R counts unit travel. With a sector convention that omits an endpoint crossing, even M−3 suffices for M≥75. Yet d261 lights every one of these pairs. This is a failure of the proposed sufficient strategy in a family with known lighting. [Ferrers theorem](../d261-review-ferrers/review.md)

**Prior coverage.** Theorem S covers at most two reflexes; both named masks have three. D124 covers opposite fixed chambers beyond a length threshold depending on chamber area, and a fixed junction with a sufficiently long capped arm. Door-122's normalized tab has fixed depth and its chamber dimensions grow with M. D128 gives a band divisibility test and conditional chain constructions. Neither gives blanket coverage of d57's thin rooms. D261 separately settles mask 4991. These statements concern the cited hypotheses, not the existence of some other chord. [Theorem S](../d15-small-r/theorems.md) · [D124 scope](../d124-review-eff-chamber/review.md) · [D128 scope](../d128-review-absorb/review.md)

**Decision.** Close the s² counting route. Fixed support permits unbounded skew at W=10; more decisively, the transfer already fails on a square coset lattice with a unique short, corner-clear vector. No room search, direction search, or census was needed. The general degree-bound question remains open.
D140 also constructs abstract marked square-tiled surfaces of unbounded prime degree with commutator support 3 and a dark pair; two forbidden fixed points do not arise as physical room corners. [D140, §§1–2 and 5](../d140-review-halfturn/review.md)
