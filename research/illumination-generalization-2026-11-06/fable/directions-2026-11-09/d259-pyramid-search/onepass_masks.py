"""Advances: T10, pyramid word. Exact one-pass lists for the four remaining masks.

Use the d172 picture with origin at the bottom left. gx and gy are successive
positive gaps in increasing coordinate order. S is in the narrow end row,
T in the rightmost column. A positive numerator increases physical x on the
vertical sweep S to T, or physical y on the horizontal sweep T to S.

    python3 onepass_masks.py 6131 4,1,1,6 2,6,1,4 1 10 9 4
    python3 onepass_masks.py --self-test

For a bounded driver use both_miss(mask, gx, gy, S, T), which short-circuits.
lists() gives both complete lists in d238's period convention and the plans.

Hand controls, all with wb = 16 > ud = 6. For 8051 only, use 13-y to read
the following ordinates in the same orientation as the other three rooms.
Each room has S=(1,10), T=(9,4) in that orientation. On the vertical sweep
n=-10, D=6, the ray reflects at x=0 and crosses the two gates at 2/3 and
7/3 before reaching x=9. With n=18 it hits the first reflex at x=4.

763: On the horizontal sweep n=-10, D=8, the ray hits the floor y=2 at
x=37/5. At x=6 and 4 it crosses at y=15/4 and 25/4, then reaches y=10.
6131: Same shot. At the extra gate x=5 the ray crosses at y=5.
8051: Native n=+10. The same trace crosses the extra gate x=2 at y=35/4
in reflected coordinates. For S at x=2 or 3 replace D=8 by 7 or 6. The
bounce at x=9-D/5 still precedes x=6. Afterward y=10(9-x)/D and each
remaining gate before S is strict.
5111: n=6, D=8 crosses x=8,6,4 at y=19/4,25/4,31/4 and ends at y=10.
With n=-10 the floor opens at x=8 before the old bounce. The ray hits y=0
at x=29/5 and ends at y=6.

Transfer of the 761 proof (conditional on that proof):
763: Both ends open at the first horizontal gate, so the centered horizontal
gate inequalities no longer justify folding at the old floor.
8051: After vertical reflection the extra opening falls on, beyond, or at
the end of the straight terminal leg from 0<F'<U to U+a, leaving all eight
vertical witnesses and all four necessary inequalities valid.
6131: The floor opens during the wound middle horizontal leg, so a prescribed
bounce there may lack a wall.
5111: The floor opens during the first horizontal leg, invalidating the old
source winding, as the n=-10 control shows.
"""

import argparse
from dataclasses import dataclass
from itertools import accumulate
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "d238-w10-theorem"))
from onepass import sweep

# Number of occupied columns in each left-aligned row, bottom to top.
ROWS = {763: (2, 3, 2, 1), 8051: (2, 3, 4, 1),
        6131: (2, 4, 3, 1), 5111: (3, 4, 2, 1)}


@dataclass(frozen=True)
class AxisSweep:
    segments: tuple
    start: int
    target: int
    distance: int

    def hit(self, n):
        return sweep(self.segments, self.start, self.target, n, self.distance)

    @property
    def period(self):
        return 2 * self.distance * lcm(*(hi-lo for lo, hi, _, _ in self.segments))

    def first_period_hits(self):
        # Every unfolded terminal image is target or its reflection about
        # origin, modulo twice the gcd of the differences of mirror levels.
        # This filter is necessary only. The exact sweep decides each candidate.
        origin = self.segments[0][0]
        step = 2 * gcd(*(wall-origin for lo, hi, _, _ in self.segments
                         for wall in (lo, hi)))
        residues = sorted({(self.target-self.start) % step,
                           (2*origin-self.target-self.start) % step})
        # Adding repeat to n changes travel*n by a multiple of the full
        # folded period on each visit. Gate positions and reflection parity
        # then repeat, by induction on visits.
        repeat = self.repeat_period()
        for base in range(0, repeat, step):
            for residue in residues:
                n = base + residue
                if n < repeat and self.hit(n):
                    yield n

    def repeat_period(self):
        periods = []
        for lo, hi, travel, _ in self.segments:
            full = 2 * self.distance * (hi-lo)
            periods.append(full // gcd(full, travel))
        return lcm(*periods)

    def complete_list(self):
        hits = list(self.first_period_hits())
        repeat = self.repeat_period()
        period = self.period
        return period, [offset+n for offset in range(0, period, repeat) for n in hits]


def axis_sweep(levels, intervals, start_axis, end_axis, start, target):
    visits = []
    lower, upper = sorted((start_axis, end_axis))
    for left, right, (lo, hi) in zip(levels, levels[1:], intervals):
        travel = min(upper, right) - max(lower, left)
        if travel > 0:
            visits.append((lo, hi, travel))
    if end_axis < start_axis:
        visits.reverse()
    segments = []
    for i, (lo, hi, travel) in enumerate(visits):
        singular = set()
        if i+1 < len(visits):
            next_lo, next_hi, _ = visits[i+1]
            # All four residual placements sweep through expanding intervals.
            # A departing wall endpoint inside the new interval is reflex.
            # A shared wall is smooth, including exact contact on a gate.
            assert next_lo <= lo and hi <= next_hi
            singular = {lo, hi} - {next_lo, next_hi}
        segments.append((lo, hi, travel, frozenset(singular)))
    return AxisSweep(tuple(segments), start, target, upper-lower)


def plans(mask, gx, gy, S, T):
    """Build vertical and horizontal sweeps for a residual rank placement."""
    rows = ROWS[mask]
    cols = max(rows)
    if len(gx) != cols or len(gy) != len(rows):
        raise ValueError("wrong gap-vector length for mask")
    if any(type(v) is not int or v <= 0 for v in (*gx, *gy)):
        raise ValueError("gaps must be positive integers")
    if any(type(v) is not int for v in (*S, *T)):
        raise ValueError("marks must have integer coordinates")
    X = list(accumulate(gx, initial=0))
    Y = list(accumulate(gy, initial=0))
    sx, sy = S
    tx, ty = T
    sr = 0 if mask == 8051 else 3
    tr = rows.index(cols)
    if not (0 < sx < X[rows[sr]] and Y[sr] < sy < Y[sr+1]
            and X[-2] < tx < X[-1] and Y[tr] < ty < Y[tr+1]):
        raise ValueError("marks must have the residual S,T placement in the module docstring")
    row_intervals = [(0, X[length]) for length in rows]
    col_intervals = []
    for col in range(cols):
        occupied = [j for j, length in enumerate(rows) if col < length]
        col_intervals.append((Y[occupied[0]], Y[occupied[-1]+1]))
    return (axis_sweep(Y, row_intervals, sy, ty, sx, tx),
            axis_sweep(X, col_intervals, tx, sx, ty, sy))


def lists(mask, gx, gy, S, T):
    v, h = plans(mask, gx, gy, S, T)
    return v.complete_list(), h.complete_list(), (v.segments, h.segments, v.distance, h.distance)


def both_miss(mask, gx, gy, S, T):
    return all(next(plan.first_period_hits(), None) is None
               for plan in plans(mask, gx, gy, S, T))


def self_test():
    for mask, gx, gy, S, T, n in (
        (763, (4,2,6), (2,6,1,4), (1,10), (9,4), -10),
        (8051, (2,2,2,6), (4,1,6,2), (1,3), (9,9), 10),
        (6131, (4,1,1,6), (2,6,1,4), (1,10), (9,4), -10),
        (5111, (4,2,2,4), (2,6,1,4), (1,10), (9,4), 6),
    ):
        v, h = plans(mask, gx, gy, S, T)
        assert v.hit(-10) and not v.hit(18) and h.hit(n)
        assert sweep(v.segments[:1], 1, 0, -6, 6)  # smooth common wall
        assert not both_miss(mask, gx, gy, S, T)
        for plan, witness in ((v, -10), (h, n)):
            period, hits = plan.complete_list()
            assert witness % period in hits
            # Check optimized residue and period filters against the raw sweep.
            assert hits == [j for j in range(period) if plan.hit(j)]
        if mask == 8051:
            for sx in (2, 3):
                v2, h2 = plans(mask, gx, gy, (sx, 3), T)
                assert v2.hit(-(9+sx)) and h2.hit(10)
        if mask == 5111:
            assert not h.hit(-10)
        print(f"{mask}: hand control passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("room", nargs="*", metavar="ARG",
                        help="mask gx_csv gy_csv sx sy tx ty")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        if len(args.room) != 7:
            parser.error("expected mask gx_csv gy_csv sx sy tx ty")
        m, xs, ys, *marks = args.room
        sx, sy, tx, ty = map(int, marks)
        vertical, horizontal, _ = lists(int(m), tuple(map(int, xs.split(","))),
                                         tuple(map(int, ys.split(","))), (sx, sy), (tx, ty))
        for name, (period, hits) in (("vertical", vertical), ("horizontal", horizontal)):
            print(name, "period", period, "hits", len(hits), hits[:6])
