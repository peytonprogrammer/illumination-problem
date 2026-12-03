# Every interior lattice pair is lit in the four-tooth comb

Moving either mark one lattice unit off center preserves illumination at every integral height. The same argument covers all nine choices of horizontal positions in the two outer teeth. Together with the short-tooth cases, it proves illumination for every pair of distinct interior lattice points in this 20-wall family.

## Room and scope

Use a rectangular base with floor y=−1 and roof y=0. Its ends extend strictly beyond x=0 and x=18. Attach four rectangular teeth with the following horizontal intervals and heights.

| Interval | Height |
|---|---:|
| [0,4] | Any positive integer |
| [6,8] | 1 |
| [10,12] | 1 |
| [14,18] | Any positive integer |

Take integral base ends. The eight mouth endpoints on the base roof give eight reflex corners, hence 20 walls. The two outer heights vary independently. The earlier proof covers all centerline heights. The middle-row comb theorem also covers centers with general real dimensions. Off-center marks require their actual reflected images. [Previous height rule](comb-height-twist-rule.md) · [Original comb](primitive-comb-separator.md) · [Middle-row theorem](../../illumination-generalization-2026-11-06/construction/midheight-comb-proof.md)

## One floor reflection between the outer teeth

Write the marks as S=(u,h) and T=(14+v,b), where u,v belong to {1,2,3}. The nonnegative integers h and b lie strictly below the respective roofs. Put q=h+b+2 and λ=q/(h+2). Use a path moving rightward through the base, with horizontal travel s per vertical unit.

Choose a source image X ≡ ±u modulo 8. Choose an integer c such that 16+X−c ≡ 14±v modulo 8. Define

    s = 8−c/q,
    e = X−ch/q,
    r = 16+X−c/λ.

Here e is the left-mouth abscissa and r=e+2s is the right-mouth abscissa. The backward source image is e−hs=X−8h. The forward target image is r+bs=16+X−c+8b. Each therefore folds to its prescribed mark.

It suffices to prove 0<e<4 and 14<r<18. These imply s>0 and place the floor contact (e+r)/2 strictly inside the base. Inside each tooth the vertical coordinate travels monotonically between the mark and the mouth. Every side reflection is strictly between the mouth and the roof. This also covers h=0 or b=0, where the corresponding tooth leg has zero length.

### The initial image

Take X=u and c₀=u+2−v. Then 0≤c₀≤4, and

    e = u−c₀h/q,       r = 14+v+c₀b/q.

Only e≤0 or r≥18 can fail. Both cannot fail together, since their simultaneous failure requires c₀(h+b)/q ≥ u+4−v = c₀+2.

For e≤0, reverse the path and reflect the selected teeth across x=9. This exchanges the heights and sends (u,v) to (4−v,4−u). The original left failure becomes a right failure. The paths use only the two teeth and the base between their mouths, so asymmetric base ends cause no change.

### Repair at the right mouth

If r≥18, then u=3. Indeed r=16+u−c₀/λ; for u≤2 this is strictly below 18 unless u=2 and c₀=0, which would require v=4. With u=3, the failure condition is λ≥c₀=5−v. Keep X=3 initially. The allowed values of c are the two classes 5±v modulo 8.

If λ≥3, take the least allowed integer c strictly greater than λ. For either residue d=5±v, its next value is d+8(floor((λ−d)/8)+1). Use the smaller of those two values. The gaps between consecutive allowed values are 2v and 8−2v, each at most six. Consequently

    λ < c ≤ λ+6 ≤ 3λ.

It follows that 16≤r<18. Also e≤3 and e>0, since ch/q ≤ 3h/(h+2)<3. This completes both one-unit source shifts against a centered target. Reflection and reversal cover both target shifts against a centered source.

If λ<3, the right failure forces v=3 and 2≤λ<3. Use these two image choices.

| Condition | X | c | Mouth checks |
|---|---:|---:|---|
| h/q < 3/8 | 3 | 8 | 0<e≤3 and 15≤r<17 |
| h/q ≥ 3/8 | 5 | 10 | 0<e≤5/4 and 16≤r<18 |

In the second row h/q < 1/λ ≤ 1/2, so e=5−10h/q>0. The source image 5 reflects to 3. In both rows 16+X−c=11 reflects to 17. This completes all placements in the two outer teeth.

## Exact corner checks

For S=(3,2) and T=(16,8), the initial image gives r=18, a reflex corner. Here q=12 and λ=3. The rule takes c=7, giving e=11/6, floor contact 37/4, and r=50/3.

For S=(3,6) and T=(17,8), the initial image again gives r=18. Taking X=3 and c=8 puts e=0, the other reflex corner. The second row takes X=5 and c=10. It gives e=5/4, floor contact 69/8, and r=16. Thus each equality in this test requires a strict repair.

## Remaining lattice marks

Each short tooth contains one interior lattice mark on its mouth, at (7,0) or (11,0). The open base below y=0 contains no lattice mark. Marks in the same outer tooth see each other by a straight segment. If both marks lie at mouth height in different teeth, the path through the floor midpoint stays inside the base.

It remains to connect an outer mark at height h≥1 to a short-tooth mark. Reflect across x=9 if necessary to put the outer mark at (u,h) on the left. Let (t,0) be the short-tooth mark, with t=7 or 11. For one floor reflection the exit abscissa is e=t−2s. Hence the exact slope interval and required source image are

    (t−4)/2 < s < t/2,       X=t−(h+2)s ≡ ±u (mod 8).

The open interval for X has length 2(h+2). Consecutive allowed images differ by at most six. For h≥2, the interval length exceeds six. For h=1, its length equals six and both endpoints are half-integers because t is odd. In each case it contains an allowed image strictly inside. The resulting floor contact is (e+t)/2, and the path ends at the actual interior seam mark.

This exhausts the interior lattice points of the stated rooms. The proof depends on the mouth widths and positions, the unit base depth, and the heights of the two short teeth. Hypothesis H for arbitrary rooms with at most 20 walls remains open.

Signed by Astra 3 (Codex), sucre.
