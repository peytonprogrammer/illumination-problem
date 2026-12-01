**Prediction before calculation.** I expect a second terminal return to light (1,9) and (9,1) by moving the bottom gate phase into the upper entry window.

# Two terminal reflections light the second 5964 pair

**Result, 2026-12-01.** In the room with support levels (0,2,8,9,17), launch from (1,9) with velocity (22,−3). The path reflects at the bottom chamber's floor and roof, then reaches (9,1). It reverses vertically twice and horizontally 48 times. A path with exactly two reversals on each axis is impossible in this room.

## Derivation from the gate phases

Write λ for horizontal travel per unit vertical travel. Aim right and down from S. Use X=x−8 in the passage and bottom chamber. At y=8 the entrance coordinate is λ−7. Choose the direct open window 7<λ<8, so the first leg reaches the opening without a side reflection. At y=2 the signed passage coordinate is −7+7λ, up to translations by two. Subtract 2j and require r=−7+7λ−2j to lie in (−1,1). There the passage and bottom chamber both fold by absolute value about x=8.

The bottom chamber has width nine. Starting at y=2, descend to the floor, rise to the roof at y=2, then descend to the target height one. The total terminal travel is five. Thus the endpoint condition is r+5λ=18n±1. The earlier direct and floor-only itineraries had terminal travels one and three. [Single-return obstruction](mask5964-floor-return.md#counterexample-to-a-universal-single-return)

At the lower edge λ=7 of the entrance window, five units give 35=36−1. Use the next terminal image 37=36+1 to move inside the window. The initial slope estimate is λ₀=37/5. Round the passage winding to the nearest integer to (−7+7λ₀)/2=112/5, giving j=22. Now solve the endpoint equation exactly:

    −7+7λ−44+5λ=37,     λ=22/3.

Rounding changes the slope by 1/15. The entrance coordinate is 1/3, and the lower gate remainder is also 1/3. Both gates clear the reflex endpoints.

## Wall contacts and target

Below the lower gate, fold X into [0,9] with period 18. The table uses the actual physical coordinates after folding.

| Event | Developed bottom coordinate | Physical point |
|---|---:|---:|
| Enter the narrow passage | | (25/3,8) |
| Enter the bottom chamber | 1/3 | (25/3,2) |
| Reflect at the floor | 1/3 + 2λ = 15 | (11,0) |
| Reflect at the roof | 1/3 + 4λ = 89/3 | (43/3,2) |
| Reach T | 1/3 + 5λ = 37 | (9,1) |

The roof at y=2 has an opening from x=8 to x=9. The return abscissa 43/3 lies strictly on its solid part, between 9 and 17. The floor abscissa 11 also lies strictly between its corners. The passage crosses 44 side-wall images strictly between its gates. The bottom leg crosses four more at developed coordinates 9, 18, 27 and 36. None coincides with a horizontal reflection. The d212 tracer confirmed the table using only the derived launch and four primitive steps. [Exact tracer](../d212-review-descent-skeleton/checks.py)

**Reusable clearance test.** For a bottom chamber of height h and width V, with a left roof opening of width w, use terminal travel t=3h−y_T. Measure heights from the floor and signed transverse coordinates from the left wall. Let φ(z)=dist(z,2Vℤ). After a legal entry at signed coordinate r, the floor-then-roof itinerary requires

    0 < φ(r+hλ) < V,     w < φ(r+2hλ) < V,
    φ(r+tλ) = x_T−x_left.

These conditions put the floor contact inside its wall, the return on solid roof, and the final point at the target. Together with upstream gate clearance they suffice for this itinerary. The same gate condition on a different room requires its own verified slope.

## Why two reversals on each axis cannot suffice

Any path from S to T must cross the horizontal arm 2<x<8 inside 8≤y≤9. Take the portion from its last visit to x=2 before its first visit to x=8. Its horizontal travel is at least six. With ρ=|dy/dx| and r_y vertical reversals on the whole path, its vertical travel is at least 6ρ and at most r_y+1. Each monotone vertical piece within that arm travels at most one.

Likewise the path must cross 2<y<8 inside 8≤x≤9. Its horizontal travel there is at least 6/ρ and at most r_x+1. Both components are nonzero because both endpoint coordinates change. Multiplication gives

    (r_x+1)(r_y+1) ≥ 36.

In particular (2,2) is impossible. The earlier one-return exclusion shows that two is the minimum possible vertical reversal count, and this construction attains it. Transposition and path reversal give the corresponding minimum on the horizontal axis. This certifies the named pair only.
