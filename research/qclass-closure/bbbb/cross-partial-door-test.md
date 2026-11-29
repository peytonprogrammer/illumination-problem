Advances: L1, scope of the rectangular-cross theorem. Shortening one door can defeat both one-arm constructions, even for a lit lattice pair.

### One shortened door

For an integer j≥0 put X=77+160j. Use the central square [−40,0]². Attach full-width right, left, and bottom arms of lengths X+3, 4, and 4. Attach the upper arm [−32,−24]×[0,16]. This strictly simple room has twelve walls. Take S=(X,−24) and T=(−25,12). The two constructions allow arbitrary transverse reflections in the chosen arm, a straight central leg, and a straight leg in the other arm. They use no terminal cap reflections.

**Reflect only in the right arm.** A central passage from (0,−u) to (−v,0) has 0<u≤40 and 24<v<32. Continuing straight from there to height 12 places the target at abscissa −v(1+12/u). Its absolute value exceeds 24(1+12/40)=31.2. The target's absolute abscissa is 25. A horizontal central segment at u=0 cannot reach the target with this itinerary either.

**Reflect only in the upper arm.** Its unfolded target images have abscissa −Z and height 12, with Z in 24±1+16ℤ. The line from S to an image crosses y=0 at abscissa (X−2Z)/3. The open doorway therefore requires

    X/2+36 < Z < X/2+48.

At X=77 this is (74.5,86.5). The consecutive available images bracketing it are 73 and 87. Each increment of 160 in X shifts the interval by five full periods. Thus this construction also misses throughout the family.

**A legal chord.** Launch from S with velocity (−1,1). At X=77 the successive reflections occur at (53,0), (13,−40), and (−32,5). The ray enters the central square at (0,−27), clears the upper mouth at (−27,0), and reaches T. Increasing X by 160 adds two full vertical periods inside the right arm before the identical remaining passage. This proves lighting for the specified pair at every j. Exact traces at X=77 and 237 reached T in three and seven reflections respectively. [Tracer](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/tracer.py)

This tests the two constructions in the [full-door theorem](cross-uncapped-turn.md). The counterexample does not decide illumination for other pairs in these rooms or for partial doors in general.
