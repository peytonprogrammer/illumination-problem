Advances: L1, nested staircases.

**Prediction before the test.** The width rounding should iterate as a sufficient test, but its worst-case loss may exhaust the opening. A five-row example with the same suffix width and different actual extension outcomes would show which datum the width omits. Use symbolic constructions only.

## Result

The fifth row defeats an induction that keeps one suffix of maximal gate clearance and discards its developed target image. Even the **entire optimal interval** can agree for two suffixes that behave differently at the preceding gate. The example below swaps the successful suffix by changing only one band height. Both rooms are lit.

There is also a sufficient condition at arbitrary depth. Write the row widths as r₁<⋯<rₙ from top to bottom, and the corresponding heights as h₁,…,hₙ. Every pair of distinct interior lattice marks is lit if

    hᵢ₊₁ ≥ (rᵢ/rᵢ₊₁) (hᵢ₊₂ + ⋯ + hₙ)       for 1 ≤ i ≤ n−2.       (1)

The condition allows arbitrarily many walls. It imposes no condition on the top height or on the gaps between consecutive widths. The unrestricted staircase conjecture remains open. The closest earlier calculations are the [Ferrers clearance proof](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d238-w10-theorem/ferrers-clearance.md) and the [five-row period examples](ferrers-lattice-return.md).

## Exact extension with one slope

Take two consecutive gates on a downward sweep. Their narrower widths are r and R, with r<R. Their vertical distances to the target are D>D′>0. A fixed downstream winding sequence has an unfolded target abscissa b and an open interval I of admissible signed abscissas at the downstream gate. For a new winding n in the band of width R, the previous gate admits exactly the following signed window within this unfolding convention:

    (−r,r) ∩ [ (D/D′) I − ((D−D′)/D′) b + 2Rn ].               (2)

Indeed a single line interpolates from the previous crossing x to b+2Rn. At the next gate subtract 2Rn from its abscissa. The result is (D′/D)x+(1−D′/D)b−2(D′/D)Rn. Requiring it to belong to I gives (2). At a strict gate the adjacent rectangular folds agree on position and velocity. Crossing the common left wall at zero gives a smooth reflection. [Reviewed gate geometry](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d170-review-ferrers2/review.md)

The phase that controls this extension is ((D−D′)/D′) b modulo 2R, once I is given. Subsequent prepends can use a different modulus. Formula (2) keeps one end-to-end slope for each chosen source image.

**Proof of (1).** Start at the last gate above the target. Its entire signed interval is admissible, since the terminal rectangle contains the target. Suppose the downstream gate admits all of (−R,R) on a fixed suffix. In (2) choose n to put the translated center within R of zero. If (D/D′)R≥R+r, the translated interval contains (−r,r), including at equality because the endpoints are open. Condition (1) implies this bound: D−D′ is the intervening row height and D′ is no larger than the total height below that row. Iterate toward the source. At the first gate choose a source image. Its gate abscissas have spacing 2rD/(D+a)<2r, where a>0 is the descent from the source to that gate.

Only gates strictly between the endpoint levels are needed. If a mark lies on a gate level, use the row in the direction of travel. Interior marks there lie inside the narrower opening. If no gate intervenes, a single row contains the direct segment. This also covers equal endpoint levels.

## A maximizing interval loses the target phase

Use widths (1/8,4,6,12,48), heights (2,t,1,1,2), source (1/16,5+t), and target (36,1). Set t=7/80 or 1/8. Multiplying all coordinates by 80 gives strictly simple lattice staircases with interior lattice marks. Write E₁,…,E₄ for the signed crossings. The target distances are 3+t,3,2,1.

Take last winding n₄=n and preceding winding n₃=n+1, for n=1 or 2. Direct interpolation gives

    E₃ = (2E₂+12)/3,       E₄ = (E₃+36)/2 − 12n.

For either n, every |E₃|<6 satisfies |E₄|<12. Imposing |E₂|<4 and |E₃|<6 therefore gives **the identical interval I=(−4,3)** at gate 2. It has maximal length over all suffixes: including arbitrary windings in the bottom row, the constant in the first numerator becomes ±36+96k+24(n₄−n₃). Every such constant is 12 modulo 24. Only +12 or −12 can pass at |E₂|<4, and either clips one unit. Every other constant has magnitude at least 36.

The two developed target images are b=36+24n+12(n+1), hence 84 and 120. For a previous crossing |E₁|<1/8 the exact gate-2 test is

    E₁ + tb/3  belongs to  (1+t/3)(−4,3) + 8ℤ.                (3)

* At t=7/80, b=84 gives tb/3=49/20. Every E₁ passes with winding zero. For b=120, the center is 7/2. Its entire radius-1/8 interval lies between 3+t and 4−4t/3, the two adjacent admissible intervals' endpoints. Every winding fails.
* At t=1/8, b=84 gives the same center 7/2, again inside that gap with the whole radius-1/8 interval. For b=120 the center is 5. Subtracting 8 puts every E₁ inside (1+t/3)(−4,3).

For the first room take the source image −435/16. Its slope in the descending coordinate is 2965/109. The signed gates are (25/1744,261/109,610/109,959/109). For the second, use −655/16 and slope 901/22. The signed gates are (3/176,−63/22,23/11,−109/22). Independent rectangular folding reaches abscissa 36 at the target level in both cases. These are two prescribed chords; no room, direction or winding search was run.

**Consequence.** A rule that treats these maximizing suffixes as interchangeable can lose a legal continuation. The example leaves room for a proof that keeps several phases, or proves that at least one succeeds without choosing it in advance. It supplies no dark pair and no lower bound on the number of phases an all-depth proof needs.

## Complete turns and every intervening height

**Correction.** The first version used bottom width 40 and omitted the terminal images ±36+80k in the maximality proof. At width 40 the terminal image 116 and (n₃,n₄)=(10,5) admit the full interval (−4,4): E₃=(2E₂−4)/3 and E₄=(E₃+116)/2−60. Width 48 restores the stated maximum of seven over all terminal images and preserves both displayed chords.

For the corrected suffix and target, the preceding band can have **any rational height t>0**. Fix either b=84 or b=120. Increasing its developed slope by 96k on descent preserves the signed joint coordinates: each of the three remaining bands has unit travel, and 96 is a multiple of twice each width 6, 12 and 48. Thus every image b+288k realizes the same interval I. At gate 1 their phases advance by 96t modulo 8. This uses the [common-period construction](ferrers-lattice-return.md) on a fixed suffix.

A phase strictly inside (1+t/3)I with clearance 1/8 admits the whole first gate. These phases form an interval of length 7(1+t/3)−1/4 before reduction modulo 8. If 96t has order at least two modulo 8, the phase spacing is at most 4. The interval length exceeds 4, so one image works.

Otherwise t=j/12 for a positive integer j. The two base phases differ by j modulo 8. For j≥7 the admissible interval has length greater than 8. For 2≤j≤6 the two phases have circular separation at least 1, while the excluded arc has length at most 5/4−7j/36<1. At j=1 the phase for b=84 is 7/3 and lies strictly inside the required interval. This covers every rational t. Since the winning suffix admits the whole first gate, any source in the open top row can reach this target.

**Next structural test.** In an arbitrary suffix with common slope period P, an extra band of height t contributes phase step tP modulo its doubled width. If that step is zero, complete turns give only the original phase. The question is whether distinct suffix families then leave a common uncovered arc after both sweep axes are available. The corrected example has no such obstruction at its specified target.
