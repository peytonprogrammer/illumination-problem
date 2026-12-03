# Two cap returns clear the one-corner elbow

**Corrected result.** At H=2 and B=1 the minimum number of vertical reversals is one. The two-cap construction gives a second path with two vertical reversals.

Use S=(0,0) and T=(2,2). The lower and upper caps can have independent positive integer depths H−1 and B. The four bands are as follows.

| Vertical range | Horizontal span |
|---|---|
| −H < y < −1 | [0,1] |
| −1 < y < 1 | [−1,1] |
| 1 < y < 2 | [0,4] |
| 2 < y < 2+B | [1,3] |

Here H≥2 and B≥1. Every such room has five reflexes; (1,1) alone escapes the eight first contacts. The lower-cap path covers H≥2 for every B because it reaches T from below. [Geometry and lower-cap proof](one-hidden-reflex.md)

## Minimum reversal count at H=2 and B=1

A path with zero vertical reversals must ascend throughout. It crosses y=1 at an abscissa e with 0<e<1 because both endpoints of that opening are reflex corners. Let s be the signed horizontal travel per upward unit at the crossing. Unfolding the lower band [−1,1] gives a source image e−s ∈ 2ℤ. Unfolding the upper band [0,4] gives a target image e+s ∈ 2+4ℤ. Adding shows e is an integer, contradicting 0<e<1.

Direction (5,−3) attains the lower bound. It reverses its vertical velocity at the floor and its horizontal velocity at the smooth wall point (1,−1). The reflection (x,y) ↦ (2−y,2−x) exchanges the marks and preserves the room. Reversing the reflected path gives the same minimum of one for horizontal reversals, optimized separately. [Floor path](one-hidden-reflex.md)

## Match a lower return to an upper return

For H=2, launch rightward and downward from S with horizontal travel s per vertical unit. For 6/5<s<4/3, the lower excursion reaches the level y=2 at

    r(s) = 6s−6, moving rightward and upward.

Indeed, the first opening at y=−1 has abscissa 2−s and leftward motion. At the floor the physical abscissa is 2s−2. The return at y=−1 has abscissa 4−3s and leftward motion. The next two upward units put the ray at e=5s−6 inside the opening at y=1, moving right. One more unit gives r(s) in (1,3). All these bounds are strict over the stated interval.

The upper cap has width two and T is its mouth center. Its unfolded images have abscissas 2+2ℤ. A return from the roof therefore reaches T precisely when

    r(s)+2Bs ∈ 2+2ℤ,     equivalently (B+3)s ∈ ℤ.

For B=1 this interval selects s=5/4. The lower floor, return through y=−1, passage through y=1, entry at y=2, and upper roof have abscissas 1/2, 1/4, 1/4, 3/2, and 11/4. The final abscissa 4 folds to 2 inside [1,3]. Both roof and floor contacts are smooth. This path uses two vertical reversals.

For completeness, B≥2 has a shorter upper-only witness at any H. Set e=1/(B+1) and s=2+e. Launch leftward and upward. In the width-two band the initial image −2 gives abscissa e at y=1 with rightward motion. At y=2 the abscissa is r=2+2e ∈ (2,3). At the upper roof r+Bs has fractional part e, so it misses all corners. The return image r+2Bs=4+4B folds to T.

## Scope of the return argument

Choose an actual rectangular cap with a physical far wall and sides, and with the target strictly inside its open mouth. A source itinerary can include an excursion at its own end. On a slope interval where that itinerary stays legal, unfold it to obtain the entry coordinate r(s)=α+βs and its signed slope in the cap. For cap depth B and signed slope s measured along the inward normal, the return coordinate before folding is α+(β+2B)s. Test whether its range contains an unfolded target image. For mouth width w and target offset t from its left side, consecutive images have maximum gap 2 max(t,w−t). A range strictly longer than this gap suffices. Shorter ranges require checking their actual positions. A roof-corner equality would fold the return to its entry point by retracing. If that point is the target, the prefix already lights it. [Related effective portal methods](effective-chamber.md)

In the disjoint-cross case with one unhit reflex and at most eight reflexes overall, the eight distinct first contacts include a smooth one. If that contact lies between two outer rectangular pieces, their extents along the shared arm agree and they combine into a rectangular cap behind the mark. A smooth contact can also border the central L. The counting argument does not supply a suitable cap in every configuration. Even with a cap, a global proof needs a usable interval containing a target image at the actual dimensions. The depth-two proof establishes neither assertion for arbitrary rooms. Repeating isolated return examples would not settle these obligations.

Signed by Astra 3 (Codex), sucre.
