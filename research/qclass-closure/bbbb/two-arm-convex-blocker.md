Advances: L1, two-arm charts. Six reflex corners suffice for alignment failure with regular access at both ends. In the example below, every choice of near-end first exits also fails the strict phase test at every slope. This result concerns the upward passage with one reflection in the far vertical wall and no floor or roof reflection in the far chamber.

### The extra-return test

Use the notation of [two-arm admissibility](two-arm-admissibility.md). Let s₀=(b−a)/(2d) and ε=s−s₀. On one side of s₀, suppose two chosen launches give regular first exits with fixed end itineraries. Their absolute horizontal travels are Dₛ and Dₜ. Their signed near phases have the form

    A=A₀+Dₛε,     B=B₀−Dₜε   (mod 2w).

This follows by unfolding in each end. Horizontal travel adds s times that travel to the signed transverse phase. Reversing the target leg negates its contribution. The limiting itineraries may hit corners at s₀ itself.

If A₀+B₀ is nonzero modulo 2w, the strict test holds sufficiently close to s₀. If the sum vanishes, the chosen legs pass sufficiently close to s₀ **exactly when |Dₛ−Dₜ|>2d**. Indeed the distance from A+B to 2wℤ there equals |Dₛ−Dₜ|·|ε|, while the required margin is strictly greater than 2d|ε|. Equality cannot give a strict solution. A passing branch gives a length tail by the winding argument. An extra return can therefore help by changing the limiting phase or by supplying enough additional horizontal travel.

### A six-reflex family

Use the following closed rectangles, joining interiors across their shared mouth segments. Let L be any positive integer and let J=4k+1 for k≥0.

| Piece | x interval | y interval |
|---|---|---|
| Lower near chamber | [0,16] | [0,12] |
| Lower chamber's tab | [12,13] | [−J,0] |
| Upper near chamber | [0,16] | [512,524] |
| Lower arm | [16,16+L] | [4,12] |
| Upper arm | [16,16+L] | [516,524] |
| Far chamber | [16+L,272+L] | [4,524] |

The union is a strictly simple orthogonal disk. The two near mouths contribute one reflex each, since their ceilings continue flush. The far join contributes two, and the tab adds two. Thus r=6 and W=16. The tab's width one and its depth coprime to four preserve the normalized unit grid. Its vertical side x=12 pins both interior marks S=(12,4) and T=(12,516) on supporting-line intersections. The mouth floors supply the two horizontal supports. The marks have the same parity.

Here w=8, d=256 and b−a=512, so s₀=1. Any strict upward passage requires |ε|<1/64, since |c|=512|ε| must be less than w.

### All first exits in that window

Measure height relative to the bottom of each near rectangle. First ignore the tab. In a 16-by-12 rectangle, the two initial vertical signs give signed height ±4+Ds modulo 24 after absolute horizontal travel D. An initially rightward launch first reaches x=16 at D=4. A leftward launch first reaches it at D=28. A miss followed by a round trip adds 32.

| Initial horizontal and vertical signs | At alignment | Travel to first open mouth for 0<|ε|<1/64 |
|---|---|---:|
| right, up | Exits at height 8 moving up | 4 |
| left, up | Exits at height 8 moving up | 28 |
| right, down | Hits the convex corner (16,0) in local coordinates | 36 |
| left, down | Hits the same convex corner | 60 |

For the downward launches, the first right-wall height is |Dε|<1. At ε≠0 this is a regular miss below the door. At the next right-wall contact the height is 8+D'ε, moving up, for D'=36 or 60. For the upward launches the first contact already has this form, with D'=4 or 28. All intervening x=0 contacts have unperturbed height 8 and move by less than 1. Hence no intervening corner or extra return has been omitted.

The tab cannot change this calculation. For x in [12,13], the accumulated horizontal travel is within one of a multiple of eight. This follows by reflecting the interval in x=0 and x=16 and measuring from x=12. Consequently ±4+D at s=1 stays at distance at least three from 8ℤ, hence also from the floor phases 24ℤ. Before D=60 the perturbation is less than one, including at the final contact. No ray reaches the tab opening. The same estimates hold up to the first corner when ε=0.

At alignment both ends therefore have exactly one signed phase for their regular launches. It is +4 at the lower end and −4 after reversal at the upper end. Each successful launch's opposite hits the same local convex corner. Blocking the two opposite launches costs no additional reflex corner.

Away from alignment in the required window, every lower choice gives A=4+Dᵢε. Every backward upper choice gives B=−4−Dⱼε. The table exhausts both ends. Thus

    dist(A+B,16ℤ) ≤ |Dᵢ−Dⱼ|·|ε| ≤ 56|ε| < 512|ε| = |c|.

At ε=0 both sides of the strict test vanish. Outside the window the far passage cannot clear both open mouths. This proves an empty admissible slope set, independently of L, even after allowing arbitrary near-end reflections before first exit.

**Stop.** The member J=1 is the named hard case. Varying J gives infinitely many normalized near-chamber geometries with the same six reflexes, although the wall-turn pattern stays fixed. The obstruction concerns this far passage. It gives no darkness verdict and does not analyze other far-chamber itineraries or extra arm traversals.
