Advances: L1 (effective degree bound), one-slit control.

**Prediction before replay.** For every integer `L ≥ 3` and all integral `x,x′`, a legal chord joins `(x,−1)` to `(x′,1)` on the opposite sheet.
**Kill criterion.** Stop if the construction needs a separate clearance inequality at each slit crossing.

## A chord with exactly one sheet change

Take two copies of the square torus of side `L`. Cut each along `[0,1] × {0}` and glue opposite banks crosswise. The two slit endpoints are forbidden. Represent the initial and target abscissas by `x,x′ ∈ {0,…,L−1}`.

Let `c` be the first multiple of `L` at or to the right of `x`. Choose the unique `X ≡ x′ (mod L)` in `[c+1,c+L]`. Put `P = X−x`. The interval from `x` to `X` contains exactly one full unit column whose left edge is a multiple of `L`, namely `[c,c+1]`. This choice also works when the marks have the same abscissa.

In the developed plane, use the following line for `0 ≤ t ≤ 1`.

    x(t) = x + Pt
    y(t) = LPt + b(t),       b(t) = −1 + (2−L)t

The endpoint has height `1−L+LP ≡ 1 (mod L)`. The single clearance inequality is `−L < b(t) < 0` on the whole segment. Both endpoint values, `−1` and `1−L`, lie strictly in that interval.

At abscissa `x+j`, the height therefore lies strictly between `(j−1)L` and `jL`. Across the next unit column, the line crosses exactly one horizontal seam, at height `jL`, strictly inside the column. No crossing occurs at an integral abscissa. Only the crossing in `(c,c+1)` lies on the slit, so the chord changes sheets exactly once and arrives at the specified target. This proves the prediction for every `L ≥ 3`.

## Exact replay

From this directory, run `python3 check_commuting_moves.py`. The tracer uses rational event times at fundamental-square edges and applies the physical slit gluing. It uses one prescribed displacement per ordered pair. Two vertical controls per room aim at the forbidden endpoints.

| L | Ordered pairs lit | Sheet changes | Horizontal seams crossed | Endpoint controls rejected |
|---|---:|---:|---:|---:|
| 3 | 9/9 | 9 | 27 | 2/2 |
| 4 | 16/16 | 16 | 64 | 2/2 |
| 5 | 25/25 | 25 | 125 | 2/2 |

## Next lemma and first room

**Desired L1 lemma, open.** Normalize each marked strictly simple orthogonal lattice room on its coarsest axis-aligned grid containing the corners and both marks. On its four-copy unfolding, let `d` count unit squares and let `s` count squares moved by the commutator of the horizontal and vertical square moves. Seek an explicit computable `f` such that `s ≤ 24` and `d > f(s)` imply that the specified distinct interior marks are lit. Each reflex gives one 3-cycle in the commutator, so `s = 3r`. A room witness must also avoid physical convex corners. They unfold to regular points.

The slit control has two branch points of angle 4π. The proof prescribes which gluing the straight chord uses. The outstanding step is to retain that control at a reflex of angle 6π on the unfolding.

**First room to test.** Use the six-wall L formed by `[0,4] × [0,2]` and `[0,2] × [0,4]`, with interior marks `(1,3)` and `(3,1)`. Their direct segment hits the reflex at `(2,2)`. This is the smallest one-reflex lattice room by area with a nondirect interior pair: each arm needs thickness at least two and must extend at least two units past the notch. The central rectangle and the two arms therefore contribute at least four squares each. Here `d = 48` and `s = 3`. Theorem S already gives lighting. The proposed test asks whether one global clearance inequality selects a legal chord through the actual room gluings.
