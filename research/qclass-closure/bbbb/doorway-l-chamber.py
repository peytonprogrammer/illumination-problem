"""Construct an L-chamber route and replay it against the polygon walls."""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import runpy

trace = runpy.run_path(str(Path(__file__).with_name("doorway-offset.py")))["trace"]
TILES = ((0, 0), (1, 0), (0, 1))


def polygon(g, trimmed, side):
    # The two ends of the opening appear separately on the polygon boundary.
    lower = [(2, 3), (2, 3-2*side), (2-side, 3-2*side), (2-side, 3-side),
             (2-2*side, 3-side), (2-2*side, 3)]
    upper = [(0, 0), (0, 1), (-1, 1), (-1, 3), (0, 3), (0, 4),
             (1, 4), (1, 5), (2, 5), (2, 3), (1, 3), (1, 1), (2, 1)]
    upper += [(2, 0)] if trimmed else [(2, -1), (1, -1), (1, 0)]
    return lower + [(2-g+x, 3+y) for x, y in upper]


def walls(g, trimmed, side):
    points = polygon(g, trimmed, side)
    assert len(points) == (20 if trimmed else 22)
    segments = []
    for a, b in zip(points, points[1:]+points[:1]):
        assert (a[0] == b[0]) != (a[1] == b[1])
        axis = 0 if a[0] == b[0] else 1
        low, high = sorted((a[1-axis], b[1-axis]))
        segments.append((axis, a[axis], low, high))
    assert all(a[0] != b[0] for a, b in zip(segments, segments[1:]+segments[:1]))
    return segments


def cross(state, axis):
    i, j, sx, sy = state
    neighbor = (i+sx, j) if axis == 0 else (i, j+sy)
    if neighbor in TILES:
        return (*neighbor, sx, sy)
    return (i, j, -sx, sy) if axis == 0 else (i, j, sx, -sy)


def schedules():
    # Each row stores the signed physical tile before and after the X crossing.
    first, second = {}, {}
    state = cross((0, 0, 1, 1), 1)
    for n in range(1, 7):
        beyond = cross(state, 1)
        first[n % 6] = state, cross(state, 0)
        second[(n+1) % 6] = beyond, cross(beyond, 0)
        state = cross(cross(state, 0), 1)
    for rows in (first, second):
        for n in rows:
            assert cross(rows[n][1], 1) == rows[(n+1) % 6][0]
    return first, second


def select(g, lam, source, side):
    x, y = source  # Inward distances from the lower box's northeast corner.
    tile = next((i,j) for i,j in TILES if 0 <= x-i*side <= side and 0 <= y-j*side <= side)
    px, py = x-tile[0]*side, y-tile[1]*side
    first, second = schedules()
    for n, (state, _) in first.items():
        if state[:2] != tile:
            continue
        sx, sy = state[2:]
        rx = px if sx == 1 else side-px
        ry = py if sy == 1 else side-py
        if rx >= ry:
            break
    else:
        raise AssertionError("missing first-strip source lift")
    w = side-rx+ry
    later = w < F(15, 32)*side
    if later:
        sx, sy = -sx, -sy
        n = next(n for n, (_, post) in second.items() if post == (*tile, sx, sy))
        ry = side-ry
        w = 2*side-w

    bias = (1+lam)*g
    delta_min, delta_max = (lam+F(1, 8))*g/4, (lam+F(1, 4))*g/4
    d0 = n*side+ry
    k = floor(((w+bias)/delta_max-4-d0)/(6*side))+1
    d = d0+6*side*k
    delta = (w+bias)/(d+4)
    tie = later and ((side+bias)/delta-4) % side == 0
    if tie:
        d += 6*side
        delta = (w+bias)/(d+4)
    assert delta_min < delta < delta_max
    if later:
        assert ((side+bias)/delta-4) % side != 0
    return later, tie, d, delta, sx, sy


def check(g, lam, source, side=8):
    source = tuple(map(F, source))
    later, tie, d, delta, sx, sy = select(g, lam, source, side)
    e = 4*delta-lam*g
    start = (2-source[0], 3-source[1])
    for trimmed in (False, True):
        hits = trace(g, False, (2-g-lam*g, 5), (sx*(1-delta), F(sy)),
                     d, 4, e, source=start, walls=walls(g, trimmed, side))
        assert hits == [0, 1, 0]
    return later, tie


if __name__ == "__main__":
    g = F(1, 129)
    cases = [(g, F(1), point) for point in
             ((1, 1), (6, 6), (12, 2), (2, 12), (15, 1), (1, 15),
              (8, 3), (3, 8), (8, F(1, 8)), (F(1, 8), 8),
              (4, 4), (12, 4), (4, 12), (F(15, 8), F(15, 8)))]
    for lam in (F(1), F(3, 2), F(2)):
        cases.extend((g, lam, point) for point in
                     ((g, g*g), (8-g, 8+g), (16-g, g), (g, 16-g)))
    cases.append((F(1, 257), F(2), (F(1, 257), F(2, 257))))
    # Arrange for the first admissible time to put w=8 exactly on grid level 414.
    bias = 2*g
    delta = (8+bias)/(8*414+4)
    y = F(1, 2)
    d = 3*8+(8-y)+48*127
    cases.append((g, F(1), (16-y+bias-delta*(d+4), y)))
    results = [check(*case) for case in cases]
    assert results[-1] == (True, True) and {s for s, _ in results} == {True, False}
    for side in (4, F(13, 2), 16):
        for x, y in ((g, g), (F(3, 2), F(1, 3)), (F(1, 3), F(3, 2))):
            check(g, F(2), (side*x, side*y), side)
    print(f"{len(cases)+9} prescribed cases in both polygons, {2*(len(cases)+9)} physical-wall replays.")
    print("Both strips and the exact grid-vertex tie passed.")
