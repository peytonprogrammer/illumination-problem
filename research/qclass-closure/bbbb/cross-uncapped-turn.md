Advances: L1. Every pair of distinct real interior points in a rectangular cross is lit, for arbitrary positive real arm lengths and widths.

A rectangular cross consists of a central rectangle and four rectangular arms. Each arm attaches along one entire side and has that side's width. The opposite arms can have different lengths. The argument also works if some arms are absent.

### One perpendicular turn

Put the central rectangle at [−W,0] × [−H,0]. Consider a source S=(X,−U) in its right arm and a target T=(−V,Y) in its upper arm. Here X,Y>0, 0<U<H, and 0<V<W. No part of the path needs to go deeper into either arm than its mark.

If XY<UV, the direct segment crosses x=0 at height (XY−UV)/(X+V), strictly between −H and 0. It then crosses y=0 strictly between −V and 0. All three parts stay in the room.

Suppose XY≥UV. Then X≥V or Y≥U. First take X≥V. Unfold only the horizontal sides of the right arm. A source image (X,−Z) has Z in either progression U+2Hℤ or −U+2Hℤ. Its segment to T crosses x=0 at an interior point of the central rectangle's right side exactly when

    XY/V < Z < XY/V + H(1+X/V).

This follows from the same intersection formula, replacing U by Z. The interval has length at least 2H. If its length exceeds 2H, it contains a member of either progression. At exact length 2H an open interval can miss only the residue class of its endpoints. The two available residues are distinct because 0<U<H. Thus a strict image always exists.

From the selected image to x=0 the line moves strictly toward the central rectangle. Its folded wall contacts therefore occur strictly between the source abscissa and the door, away from all corners. Beyond the door, the segment lies between x=−V and x=0 until reaching T. It crosses the central rectangle's top side strictly inside its opening and stays in the upper arm. If Y≥U, reverse the path and interchange axes. The identical argument uses a window of length W(1+Y/U) and two distinct residues modulo 2W.

### All pairs and the prior result

Marks in the same horizontal or vertical bar have a direct segment by convexity. If the segment lies along a bar's side, both interior endpoints on that side lie within the other bar's open span. The segment then lies there too. All other pairs lie strictly in perpendicular arms and satisfy the lemma after reflection or rotation.

The earlier [capped-arm proof](cross-placement.md) gave all-real lighting for odd b≥15 in the width-four symmetric cross. It also prescribed midpoint parity for certain lattice pairs. The new argument uses its doorway interval and chooses the direction of travel. It removes the length threshold for ordinary illumination. It makes no assertion about midpoint parity.

### An exact equality check

In the symmetric cross [−7,7]×[−2,2] ∪ [−2,2]×[−7,7], take S=(−5/2,−1/2) and T=(−3/2,−7/2). This gives equality in both ratios after a half-turn and translation. The direct ray with velocity (1,−3) hits the reflex corner (−2,−2). The [exact tracer](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d256-review-two-arm-phase-matching/tracer.py) reaches T with velocity initially (1,8), reflecting once at (−35/16,2). Both directions were prescribed.

**Independent review.** A separate agent reviewed the all-real theorem and returned SOUND with no mandatory corrections. The review checked strictness at equality, velocity across the seam, reversal, and marks on bar edges. This was a same-model proof review.

**Scope.** The proof needs full adjoining openings and uninterrupted reflecting sides up to the marks on the arm chosen for unfolding. The [partial-door example](cross-partial-door-test.md) shows both one-arm constructions can miss when only one door is shortened.
