Advances: T10, pyramid. Mask 8051 inherits the reviewed 761 proof. Mask 6131 has an infinite family outside the proposed clearance argument.

### Mask 6131

Use the 761 frame. The four row widths from the bottom are e,V,u,w, with w<e<u. Write U=h+d and Z=U+a. The horizontal sweep travels left from T toward S. The 761 horizontal construction uses the actual terminal image and has no reflection after its last gate. If F is its physical height there, its slope per unit of leftward travel is

    0 < F < U,    s = (Z−F)/(w−x) > a/(w−x).

Trace that ray backwards across the strip from w to e. Its height decreases until it hits the old floor at zero. Thus the chord transfers unchanged exactly when s(e−w)<F. At equality it hits the new reflex (e,0). Above equality it requires a reflection where the old floor has been removed. The new room can still have another chord. In particular, if a(e−w) ≥ U(w−x), **every** horizontal witness of this 761 construction loses clearance.

**Prediction check.** I expected the earlier vertical-miss control (24,30,1800;2,16,5,6;1,90,4,15) to lose clearance near e=u. Its recorded horizontal numerator 56 gives s=56/89 and F=937/89. Even (u−w)s=336/89<F, so this chord survives every floor position.

**An infinite family.** For any integer p≥11 take

    w=p, e=2p−1, u=2p, V=32p,  q=2, h=9, d=1, f=2,
    x=p−1, z=16p, a=1, b=8.

All gaps and both marks satisfy the strict placements. Here U=10, w−x=1, and e−w=p−1≥10. The preceding inequality excludes all inherited horizontal witnesses. The complete vertical list is also empty, as follows.

A terminal image is Zᵥ=±z+2Vj=(16+32t)p for some integer t. Develop the first gate with source image ±(p−1)+2pk and second-gate translation 2ui. The [761 gate formulas](../d238-w10-theorem/mask761-proof.md) give

    R=(Zᵥ−32pi)/9,    Fᵥ=R+8E/9,
    10E=9(±(p−1)+2pk)+Zᵥ+4pi.

A legal vertical chord needs |E|<p and |Fᵥ|<2p. These windows are necessary here because both expansions share the left wall. Unfold at the first gate using its signed coordinate in (−p,p). At the second gate subtract a middle-strip period to put its signed coordinate in (−2p,2p). The two outer endpoints are reflex and the shared left wall is smooth. Allowing both terminal signs accounts for reflections in the last strip.

If i differs from t and t+1, then |R|≥48p/9. The correction 8|E|/9 is too small. At i=t, the only first-gate representatives in (−10p,10p) for 10E are 7p±9, by reduction modulo 18p. Both give E>p/4, but R=16p/9 requires E<p/4. At i=t+1 the representatives are −7p±9. Both give E<−p/4, but R=−16p/9 requires E>−p/4. This proves the vertical miss for every p≥11.

**Named exact control.** At p=24 the complete vertical list has zero hits in period 15,360. In the checker's bottom-origin frame the horizontal ray starts at (384,3) with displacement (−361,376). At x=48,47,24 its ordinates are respectively 3957/361, 4331/361, 4317/361. At x=47 it is moving down. It reflects off the new floor y=0 before reaching x=24, then reaches S=(23,13). These fractions follow by folding through intervals [2,11], [2,12], [0,12], [0,14]. All three gate crossings avoid corners. The same room can be passed to [onepass_masks.py](onepass_masks.py) with arguments `6131 24,23,1,720 2,9,1,2 23 13 384 3`.

The family disproves universal transfer by the four old inequalities and their original horizontal construction. Only the p=24 full-room hit is asserted here. The family poses a concrete test for witnesses that use the new floor.

### Mask 8051

The [recorded 8051 review](review-8051.md) returns SOUND for the transfer of the constructed 761 window witnesses. Use reflected ordinate Y₃−y, where Y₃ is the top of the native widest row. The reflected row widths are c,V,u,w with 0<c<w<u<V. The vertical sweep stays above the broad row's floor, and its visited strips coincide with 761. The horizontal sweep traverses [0,h] then [0,U]. After the gate at w, the straight segment from F to U+a lies wholly in (0,U+f). When x<c it crosses the extra grid line above (c,0). When x=c it terminates at an interior point there. When x>c it ends before the line. All four necessary inequalities and the eight-witness certificate therefore apply. These three cases exhaust the [d169 residual ranks](../d169-review-d15r3/checks.log). Together with d169 this closes mask 8051 for distinct real interior points, including lattice marks.
