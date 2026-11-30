Advances: L1, nested staircases.

**Prediction.** Divisible widths and heights can freeze the phases of complete turns at every gate on both axes. I expect other windings to survive. Test whether that survival has a symbolic criterion rather than a single example. No room or direction search.

## Result

Both sweeps can have zero complete-turn phase shift at every gate. In a family with arbitrarily many rows, the direct segment fails and the same pair still has a one-pass witness. The construction gives a broader theorem: every pair of interior marks with both coordinates odd is lit in the dyadic staircases specified below. This result awaits independent review.

## Select a single slope by congruences

Take a staircase with rows [0,rᵢ] increasing in width from top to bottom. Assume each width divides the next. Between a higher source (x,yₛ) and a lower target (z,yₜ), use the rows from the source row to the target row. Put D=yₛ−yₜ. Let dᵢ be the height of gate i above the target. All coordinates and widths are integral. Consider marks strictly inside their rows for the following construction.

Aim upward from the target with horizontal displacement s per unit rise. Define U(y)=z+(y−yₜ)s. The exact gate requirement at the passage from width R=rᵢ₊₁ to r=rᵢ is

    dist(U(yₜ+dᵢ), 2Rℤ) < r.

Indeed the physical crossing in the wider row is the fold of U into [0,R]. At a strict crossing both folds agree in position and velocity: every shift by 2R is a multiple of 2r. The new fold therefore sends a neighborhood of the crossing to the same physical segment. This argument traces the actual ray upward, even though the construction chooses its winding corrections in the other order. A straight vertical ray along a smooth-wall segment is unnecessary in the application below.

Start with any slope s₀ such that z+Ds₀ is a signed image of x modulo twice the source row width. Let rₐ be the source width. Sufficient initial conditions at each gate are

    gcd(dᵢ, R/r) = 1,      z+dᵢs₀ is outside r+2rₐℤ.                (1)

Process gates from the narrowest to the widest. At gate i, take the nearest integer j to (z+dᵢs)/(2r). Add 2rk to s, with 0≤k<R/r and

    dᵢk ≡ −j  (mod R/r).

The coprimality gives k. The signed remainder now has magnitude strictly below r modulo 2R. Every correction is a multiple of 2rₐ. Thus (1) excludes ties at the current slope too, because every odd multiple of r belongs to r+2rₐℤ.

All previously cleared gates have wider-side periods dividing 2r. Their heights above the target are integral, so this correction leaves their residues unchanged. It also preserves the source congruence. The total correction is at most the telescoping sum 2Σ(R−r)=2(r_target−r_source). This constructs one slope through every gate. The terminal row's arbitrary reflected target images are already included by folding from the physical target. [Earlier suffix phase test](staircase-fifth-step.md)

## A family with no gate ties

Suppose all widths and horizontal wall levels are even integers, and every successive width ratio is a power of two. Take any two interior lattice marks with both coordinates odd. Marks at the same height or in the same row have a direct segment. Otherwise order them as above. Every dᵢ is odd, so it is invertible modulo R/r.

Choose s₀=(±x−z)/D. For odd x,z, exactly one of x−z and −x−z is 2 modulo 4. The other is divisible by 4, possibly zero. Select a numerator whose power of two differs from that of D. This is always possible since the two powers differ, with zero treated as divisible by every power of two. The reduced slope either has an even denominator, or has an even numerator and odd denominator (including slope zero).

In the first case dᵢs₀ has even denominator in lowest terms. In the second, if dᵢs₀ is integral it is even. Since z is odd, z+dᵢs₀ is never an even integer. Every correction preserves this property. All gate widths r are even, so no gate tie occurs. The congruence construction lights the pair. Equivalently, after halving both coordinates this lights every pair of unit-cell centers in an integer staircase with successive width ratios powers of two. For this corollary the widths themselves need not be powers of two.

## Simultaneous zero phase shift

For n≥3 take widths 2,4,…,W=2ⁿ, with the same supporting coordinates horizontally and vertically. Its boundary steps go through the reflex corners (2,W/2),(4,W/4),…,(W/2,2). Use S=(1,W−1) and T=(W−1,1). These points are interior. The direct line x+y=W fails the first gate because W/2>2.

Every downstream suffix includes a unit of travel in the terminal band of width W. The least positive slope change producing complete turns in every band of that suffix is exactly 2W. The terminal unit forces a multiple of 2W, and every other travel is integral with doubled width dividing 2W. Hence prepending any intermediate row of integer height t gives phase shift 2Wt equal to zero modulo that row's doubled width. Reflection across the diagonal exchanges the marks and preserves the room, so this calculation holds on both sweep axes at every prepend. The preceding theorem nevertheless gives a one-pass chord for every n.

At n=5 begin with slope −16/15. In narrow-to-wide order the correction digits are 0,1,1,0. Exact folding at the resulting slope 344/15 from T gives abscissas 151/15, 19/5, 7/15 and 1 at the four gates, then 1 at S. Each gate crossing is strict. No room or direction search was run.

**First open step.** When successive widths do not divide, the corrected slope can alter a gate already cleared. The proof also leaves mark classes where gate ties persist. Simultaneous failure of all one-pass paths in an unrestricted staircase remains undecided. Zero phase shift in both axes alone cannot establish it.
