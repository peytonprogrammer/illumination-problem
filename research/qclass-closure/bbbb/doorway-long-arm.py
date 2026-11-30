"""Construct prescribed witnesses in the integer-arm family and replay each wall hit."""
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path
import runpy

previous = runpy.run_path(str(Path(__file__).with_name("doorway-l-chamber.py")))
trace = previous["trace"]


def first_strip(p, q):
    vertical = [(0, j, (-1)**(j-1), 1) for j in range(1, q)]
    horizontal = [(i, 0, 1, (-1)**(i-1)) for i in range(1, p)]
    def homeward(arm):
        return [(i, j, -sx, -sy) for i, j, sx, sy in reversed(arm)]
    return (vertical + homeward(vertical) + [(0, 0, 1, -1)]
            + horizontal + homeward(horizontal) + [(0, 0, -1, 1)])


def verify_schedule(p, q):
    orbit = first_strip(p, q)
    tiles = {s[:2] for s in orbit}
    def move(state, axis):
        i, j, sx, sy = state
        next_tile = (i+sx, j) if axis == 0 else (i, j+sy)
        if next_tile in tiles:
            return (*next_tile, sx, sy)
        return (i, j, -sx, sy) if axis == 0 else (i, j, sx, -sy)
    assert len(tiles) == p+q-1 and len(set(orbit)) == 2*len(tiles)
    for state, following in zip(orbit, orbit[1:]+orbit[:1]):
        assert move(move(state, 0), 1) == move(move(state, 1), 0) == following


def launch(p, q, a, g, lam, source):
    states = first_strip(p, q)
    N = p+q-1
    x, y = source
    for row, (i, j, sx, sy) in enumerate(states, 1):
        px, py = x-i*a, y-j*a
        if not (0 <= px <= a and 0 <= py <= a):
            continue
        rx = px if sx == 1 else a-px
        ry = py if sy == 1 else a-py
        if rx <= ry:
            break
    else:
        raise AssertionError("no signed square for source")
    # The second strip after a vertical crossing has the first strip's before-state.
    w = a+ry-rx
    bias = (1+lam)*g
    low, high = lam*g/4, lam*g/3
    d0, period = row*a+ry, 2*N*a
    k = floor(((w+bias)/high-4-d0)/period)+1
    d = d0+k*period
    delta = (w+bias)/(d+4)
    assert low < delta < high
    event = "regular"
    switch = (a+bias)/delta-4
    if switch < d and switch % a == 0:
        # Row m-1 approaches the corner on the two signed forward sides of its tile.
        m = int(switch/a)
        i, j, vx, vy = states[(m-2) % (2*N)]
        vertex = (i+int(vx > 0), j+int(vy > 0))
        tiles = {state[:2] for state in states}
        incident = sum((vertex[0]-h, vertex[1]-v) in tiles
                       for h in (0, 1) for v in (0, 1))
        assert incident in (1, 2)
        event = "smooth" if incident == 2 else "convex"
        if incident == 1:
            d = 2*switch-d
            assert 0 < d < switch
            sx, sy = -sx, -sy
    return d, delta, sx, sy, event


def walls(p, q, a, g, trimmed):
    upper = previous["polygon"](g, trimmed, a)[6:]
    points = [(2, 3), (2, 3-q*a), (2-a, 3-q*a), (2-a, 3-a),
              (2-p*a, 3-a), (2-p*a, 3)] + upper
    assert len(points) == (20 if trimmed else 22)
    segments = []
    for start, end in zip(points, points[1:]+points[:1]):
        assert (start[0] == end[0]) != (start[1] == end[1])
        axis = 0 if start[0] == end[0] else 1
        lo, hi = sorted((start[1-axis], end[1-axis]))
        segments.append((axis, start[axis], lo, hi))
    assert all(s[0] != t[0] for s, t in zip(segments, segments[1:]+segments[:1]))
    return segments


def check(p, q, a, g, lam, source):
    a, g, lam = F(a), F(g), F(lam)
    assert a >= 4 and 0 < lam*g <= F(1, 2*(p+q-1)) and 1 <= lam <= 2
    source = tuple(map(F, source))
    d, delta, sx, sy, event = launch(p, q, a, g, lam, source)
    for trimmed in (False, True):
        hits = trace(g, False, (2-g-lam*g, 5), (sx*(1-delta), F(sy)),
                     d, 4, 4*delta-lam*g, source=(2-source[0], 3-source[1]),
                     walls=walls(p, q, a, g, trimmed))
        assert hits == [0, 1, 0]
    return event


if __name__ == "__main__":
    cases = []
    for p, q in ((3, 2), (2, 3)):
        verify_schedule(p, q)
        a, g = F(4), F(1, 129)
        for lam in (F(1), F(3, 2), F(2)):
            for pt in ((g*g, g), (p*a-g, g), (g, q*a-g), (a-g, a+g),
                       (a, a/2), (a/2, a), (a/2, a/2), (F(5, 8), F(5, 8))):
                cases.append((p, q, a, g, lam, pt))

    # Prescribe both kinds of exact vertex contact in the horizontal four-square L.
    for grid_row, expected in ((202, "convex"), (203, "smooth")):
        p, q, a, lam = 3, 2, F(4), F(1)
        ratio = lam/3-F(1, 4*grid_row)
        g = a/(ratio*(a*grid_row+4)-(1+lam))
        delta, bias = ratio*g, (1+lam)*g
        y = F(1, 4)
        d0 = 2*q*a-y
        d = d0+32*floor(((2*a-F(1, 2)+bias)/delta-4-d0)/32)
        x = 2*a-y+bias-delta*(d+4)
        assert check(p, q, a, g, lam, (x, y)) == expected

    for p, q in ((2, 3), (3, 2)):
        g = F(1, 16)
        for lam in (1, 2):
            cases.extend((p, q, 4, g, lam, pt) for pt in
                         ((g, g), (4*p-g, g), (g, 4*q-g), (3, 1)))
    for p, q in ((3, 2), (2, 3)):
        cases.append((p, q, 4, F(1, 8), 1, (1, 1)))
    for p, q, side in ((2, 2, 4), (4, 2, 8), (2, 4, 4), (3, 3, F(13, 2)), (3, 4, 4)):
        verify_schedule(p, q)
        g = F(1, 4*(p+q-1))
        for pt in ((side*(p-1)+side*F(2, 3), side*F(1, 4)), (g, q*side-g)):
            cases.append((p, q, side, g, 1, pt))
    for case in cases:
        check(*case)
    print("Four-square L: 68 inputs, 136 physical-wall replays. Both orientations and exact vertex cases passed.")
    print("Other arm lengths: 10 inputs, 20 physical-wall replays. All passed.")
