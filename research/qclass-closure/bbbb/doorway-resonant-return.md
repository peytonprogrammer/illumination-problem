Advances: L1. Repeated reflections in a rectangular chamber resolve a shrinking doorway for a class of rational limiting directions, including every opening in the rigid cov279 family.

# First crossing of a shrinking doorway

The [six-reflex shared-width example](shared-width-and-stops.md) lights its two specified marks for every real opening width 0<g≤1. The earlier argument rules out every vertically monotone path for g≤1/2 and obtains light at irrational parameters from a deformation theorem. The construction below also covers every rational specialization. It gives an explicit trajectory.

## The six-reflex example

The lower box is [0,2] × [0,2], with source (1/2,1). The next horizontal run is (2−g,5−g) at heights 2<y<3. The target (4−g,3) is interior in the full staircase. The open door on the lower ceiling is (2−g,2).

For g>1/2 the direct segment crosses inside the door. For 0<g≤1/2 set

    n = floor((1/2+g)/(2g)) + 1
    d = 2n−1
    δ = (1/2+g)/(d+1)
    u = g−δ
    s = 2−δ.

Measure time in units of absolute vertical travel. Launch right with horizontal speed s and vertical speed of magnitude one. Start upward for d≡1 modulo 4 and downward for d≡3 modulo 4. At time d the ray reaches the ceiling moving upward. The unfolded abscissa 1/2+ds equals 2−u modulo 4, on the right-moving sheet. Here g/2≤δ<g and 0<u<g. One more unit of upward travel takes the ray directly to the target since (2−u)+s=4−g.

Every earlier horizontal wall visit occurs at time d−2j>0. Its unfolded abscissa modulo four is 2−u+2jδ. This lies strictly between 2 and 5/2 since dδ=1/2+u. Thus these visits avoid the corners. At any earlier ceiling visit j≥2. Then 4δ−u=5δ−g>g, so the folded point lies strictly left of the door. This proves first crossing, including at g=1/2. The [rational checker](doorway-resonant-return.py) tests all horizontal wall contacts on the prescribed paths. At g=1/1000 the construction makes 250 such contacts before entering the door. This is a count for this trajectory, not a minimum.

## A rectangular chamber and a fixed upper route

Let the lower chamber be the rectangle [0,W] × [0,H], with an arbitrary interior source (x,y). Its only opening is (W−g,W) on its ceiling. At g=0 a sealed upper orthogonal chamber meets it at the lower-left convex lip (W,H). Translate the upper chamber and its interior mark left by g. Assume the physical room is strictly simple and has exactly the stated opening for small positive g.

Suppose a finite path in the sealed upper chamber starts at that lip, enters its open northeast quadrant, and ends at the mark. Its open path avoids every corner, including the starting lip, and every wall reflection is transverse. Write h for its total absolute vertical travel and s₀>0 for its initial horizontal displacement per unit of vertical travel. In the development of this word the target has coordinates (hs₀,h) relative to the lip. Suppose Hs₀/W=p/q in lowest terms, with p,q>0. Define R=2qH. At slope s₀ the lower rectangle returns to the same unfolded ceiling phase after vertical travel R.

**Sufficient condition.** If h<R, both marks are lit for every sufficiently small positive g. The ray crosses the doorway once and follows the prescribed upper route. The statement allows any finite number of turns in that upper route.

**Upper matching.** Cross at W−u, where 0<u<g. The upper starting abscissa relative to its moving lip is g−u. At slope s=s₀−δ with hδ=g−u, the developed endpoint is exactly the marked target. For sufficiently small g the finite word persists. The first segment enters the open quadrant. Later segments have positive clearance from all corners. Any old bottom-wall hit away from the lip stays outside the shrinking opening. Thus this upper path stays in the upper chamber after crossing.

**Lower launch phase.** Allow a starting unfolded abscissa X=±x and a first ceiling time H±y, choosing the signs independently. Subsequent ceiling times add 2H. Put γ=W/q. There is a ceiling time d₀ with 0<d₀<R and a phase 0≤θ≤γ for which

    X + d₀ s₀ = W + θ  (mod 2W).

Indeed, successive ceiling times add 2γp to the abscissa. In q visits this realizes every translate by 2γ modulo 2W. Reversing the two signs puts the initial offset from W in the negative residue class modulo 2γ, since 2(Hs₀−W) is divisible by 2γ. One choice therefore gives a representative in [0,γ]. Every d=d₀+jR has the same phase.

**Positive phase.** Take the first such d strictly greater than hθ/g. Set

    δ = (θ+g)/(d+h),    u = g−hδ.

For sufficiently small g the excess d−hθ/g lies in (0,R]. Thus 0<u<g, δ/g tends to 1/h, and u/g tends to zero. The lower arrival phase at speed s=s₀−δ is exactly W−u since dδ=θ+u. It reaches the door moving right and upward.

At an earlier floor or ceiling visit d−jH>0, the unfolded abscissa modulo 2W is

    W−jHs₀ + (jHδ−u).

The quantity in parentheses lies strictly between zero and θ≤γ for all sufficiently small g. The lower bound follows from Hδ>u, uniformly for j≥1. The upper bound follows from jH<d. The base term is a multiple of γ, so no wall visit hits a corner. At an earlier ceiling j is even. If its base phase differs from W, the distance to W on the phase circle was at least 2γ and remains greater than γ. If its base phase equals W, then jH≥R and jHδ−u≥Rδ−u>g for small g, since R/h>1. The positive offset is less than γ≤W. In either case the earlier visit misses the open door and its endpoints.

**Zero phase.** Use the first resonant ceiling time d₀ for the selected launch. Set δ=g/(d₀+h), u=d₀δ. At g=0 no earlier ceiling visit is at W, because the ceiling phases repeat with period R. There are finitely many earlier visits. Small g preserves their separation from the doorway. A previous corner coincidence at positive travel b moves away by bδ; all other wall hits retain clearance. The final arrival again has phase W−u. This aligned-source case works for any h.

**Primitive upper leg.** On one common integral grid suppose the developed upper displacement is (mA,mB), with gcd(A,B)=1 and h=mB. Then

    h/R = m gcd(HA,WB)/(2WH).

The gcd divides WH because it divides both WHA and WHB. In particular, a primitive displacement (m=1) gives h≤R/2, regardless of the upper word length. This supplies a grid test on a given upper sight line. A rational upper mark need not have such a sight line by the present argument.

## Why a long upper route can defeat lower waiting

For the same upper word, h≥R prevents arbitrarily many lower ceiling visits. Indeed the preceding visit at time d−R, if positive, would have unfolded phase W−u+Rδ modulo 2W. Since Rδ≤hδ=g−u, this lies strictly inside (W−g,W+g). Its folded point would already be in the doorway. If such single-crossing paths exist at arbitrarily small g, then d≤R. One of finitely many launches and ceiling times must recur. Passing to the limit forces its phase to equal W at s₀. Thus for this fixed, rightward upper word the short-return condition h<R or a zero-phase launch is also necessary for arbitrarily small openings.

The equality case can defeat all upper windings at once. Use the same lower box and source as above. Take upper rectangle [2−g,12−g] × [2,7] and target (10−g,6). For 0<g≤1/2, every lighting path must reverse vertical motion in the upper chamber. To prove this, consider the first entry through W−u, with W=2. If the ray stays upward in the upper rectangle until it reaches the target, its signed slope in physical coordinates at entry is

    s = s₀−(g−u)/4,    s₀ ∈ {±8+20j : j integer}/4.

Every such s₀ is an integer. Choose the unfolded lower horizontal chart that agrees with physical coordinates at entry. Four vertical units earlier, the phase would equal 2+g−2u modulo four, strictly inside the folded opening. Hence lower travel is at most four, leaving only d=1 or 3. The unfolded source abscissa must equal 2−u−ds modulo four. Its distance from the integer 2−ds₀ is strictly less than 1/2 since −u+d(g−u)/4 lies in (−g,3g/4). Yet any source image is a half-integer. This contradiction permits every horizontal winding and either sign. An earlier exit back to the lower chamber would itself require an upper vertical turn.

The same two-rectangle family is lit for all sufficiently small g by interchanging chambers and rotating the picture by 180 degrees. The waiting chamber now has height five. The opposite lip reaches the former source directly with vertical travel one and rational slope. The sufficient condition holds since the return period is at least ten. This example distinguishes failure of waiting on a particular side from darkness.

## Scope

The first-return construction settles a rigidly translated upper chamber with an accessible rational lip direction satisfying the return test. It assumes a full rectangular waiting chamber, solid sides and floor, and one top opening. It does not require an eight-reflex bound. In a general shared-width deformation the lower return may leave the rectangular run, the upper word may vary, or the limiting lip may be inaccessible. The six-reflex family's all-width conclusion uses its explicit formula. The proof and checker have not received independent review.
