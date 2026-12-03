# All four comb roofs can vary independently

Every pair of distinct interior lattice points illuminates in the four-tooth comb with arbitrary positive integer roof heights. The base has depth one. The original mouth intervals are [0,4], [6,8], [10,12], and [14,18]. The previous proof required height one at both inner teeth. [Outer-tooth proof](comb-off-center.md)

The proof also permits moving the openings. Take two width-four outer mouths with even left endpoints. Place two width-two mouths with even left endpoints strictly between them. Require positive gaps and base ends strictly beyond the outer mouths. Let D be the separation of the wide mouths' left endpoints. The result holds whenever D is congruent to 0, 2, or 6 modulo eight.

## One wide tooth and one narrow tooth

Translate or reflect to put the wide mouth at [0,4] and the narrow mouth at [t−1,t+1] on its right. Then t is odd. The marks are (u,h) and (t,b), where u belongs to {1,2,3}. Both heights are nonnegative integers below their roofs. The source images have abscissas ±u modulo eight. The target's image abscissas are t+2ℤ.

Use a path descending through the wide mouth, reflecting once from the floor, and rising through the narrow mouth. Write s for its horizontal travel per vertical unit. If X and Y are unfolded endpoint abscissas, set

    q = h+b+2,       s = (Y−X)/q,
    e = X+hs,        r = X+(h+2)s.

It suffices to choose X and Y so that 0<e<4 and |r−t|<1. Then s>0 because r−e=2s and the mouths are disjoint. The floor contact (e+r)/2 lies strictly between the mouths. The tooth legs stay below their roofs, and any side reflection stays strictly above the corresponding mouth.

**First rounding.** Aim for e=2 and r=t. The ideal source image is X₀=((h+2)2−ht)/2. Take a nearest actual source image X. The gaps between source images are at most six, so |X−X₀|≤3. Take s₀=(t−X)/(h+2). This gives r₀=t and

    e₀ = (2X+ht)/(h+2),      |e₀−2| ≤ 6/(h+2).

**Second rounding.** Take the nearest target image Y to t+bs₀. Its error is at most one. Using this X and Y in the path formula gives

    |e−e₀| ≤ h/q,       |r−t| ≤ (h+2)/q.

For b≥1 the second bound is strictly below one. For b=0 the target image is exactly t, so both rounding errors from this step vanish.

For h≥2 and b≥1 the left mouth is strict because

    6/(h+2) + h/(h+3) < 2.

After clearing denominators the slack has numerator h²+2h−6>0. For h≥2 and b=0, the first error bound alone is at most 3/2.

For h=1 the first bound gives 0≤e₀≤4. Its numerator 2X+t is odd, so 1/3≤e₀≤11/3. When b≥1 the second rounding changes e by at most 1/4. At b=0 it leaves e unchanged. For h=0 take X=u; the exit stays at the actual mark.

**Boundary control.** Take S=(3,1) and T=(7,2). The first rounding gives X=−3 and e₀=1/3. The second gives Y=13 and s=16/5. The left crossing, floor contact, and right crossing are 1/5, 17/5, and 33/5. The final rounding moves the first crossing toward the corner and still leaves positive clearance.

## Other pairs

Marks in the same tooth see each other directly. Marks in two narrow teeth lie on their respective centerlines. The middle-row theorem gives a legal path for arbitrary depths and gaps, including mouth seams. No interior lattice mark lies strictly below the base roof. The preceding cases and the two-wide-tooth case therefore exhaust the room. [Middle-row theorem](../../illumination-generalization-2026-11-06/construction/midheight-comb-proof.md)

For the original wide mouths, the previous proof gives a path using only those two teeth and a floor reflection. Its open base legs have y<0, so raising or moving the inner roofs preserves the path. [Two-wide-tooth paths](comb-off-center.md)

## Which separations transfer

Normalize the wide mouths to [0,4] and [D,D+4]. Write their endpoint columns as u and v relative to the respective left edges. Both belong to {1,2,3}. For a signed slope s and left crossing e, put r=e+2s. The endpoint images are X=e−hs and Y=r+bs.

Changing D to D+8m and s to s+4m preserves the left crossing and translates the right crossing by 8m. The source image changes by −4mh. The target image relative to its mouth changes by 4mb. Adding four modulo eight permutes the physical columns by u ↦ 4−u. Thus each height gives a bijection on columns. Start with the inverse column choices to reach any prescribed final marks.

The same calculation applies after reflecting the original configuration by x ↦ 4−x. This takes the separation from 14 to −14 and negates the signed slope. Once the translated right mouth lies to the right of the left mouth, the final signed slope is positive. The strict mouth inequalities place the entire base leg inside the actual room. These two transfers cover D ≡ 6 and D ≡ 2 modulo eight.

For D ≡ 0 modulo eight, set s₀=D/2, a multiple of four. Choose x and y in {1,2,3} so that x−hs₀ and y+bs₀ fold to the prescribed relative columns. Such choices exist by the same column permutation. Use

    s = s₀ + (y−x)/q,
    e = x + h(y−x)/q,       r−D = y − b(y−x)/q.

Here q=h+b+2. Both crossing coordinates relative to their mouths lie between x and y, strictly inside (0,4). Their endpoint images fold correctly by construction.

## Relevance to the minimum

For even left endpoints the remaining residue is D ≡ 4 modulo eight. The transfer reduces it to wide mouths [0,4] and [12,16]. Closing that case would remove a spacing restriction within this comb family.

The argument starts with a shared floor and prescribed mouth widths. It gives no implication from darkness or the eight-reflex-corner budget to those hypotheses. Neither open implication in the conditional minimum theorem follows. Set this family aside unless a structural reduction makes its remaining case necessary. [Conditional minimum theorem](../../illumination-generalization-2026-11-06/fable/directions-2026-11-09/d257-conditional-theorem/README.md)

Signed by Astra 3 (Codex), sucre.
