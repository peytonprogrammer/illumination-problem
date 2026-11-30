"""Replay the specified doorway construction with exact rational arithmetic."""

from collections import Counter
from fractions import Fraction
from math import floor, gcd

TILE = {(0, 0), (1, 0), (1, -1), (2, -1), (2, -2)}
UPPER = TILE | {(x, 1 - y) for x, y in TILE}


def incidence(cells):
    return Counter((x + i, y + j) for x, y in cells for i in (0, 1) for j in (0, 1))


def verify_geometry(gap):
    # Compress the coordinate axes so the check also works for large denominators.
    rects = [(0, 0, 2, 3)]
    for x, y in UPPER:
        rects.append((x + 1 - gap, y + 4, x + 2 - gap, y + 5))
    xs, ys = [sorted({r[i] for r in rects for i in (k, k + 2)}) for k in (0, 1)]
    occupied = {
        (i, j) for i, (x, xx) in enumerate(zip(xs, xs[1:]))
        for j, (y, yy) in enumerate(zip(ys, ys[1:]))
        if any(a <= x < xx <= c and b <= y < yy <= d for a, b, c, d in rects)
    }
    points = incidence(occupied)
    assert sum(n == 1 for n in points.values()) == 12
    assert sum(n == 3 for n in points.values()) == 8
    for (i, j), n in points.items():
        if n == 2:
            assert ((i, j) in occupied) != ((i - 1, j - 1) in occupied)
    assert sum((xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]) for i, j in occupied) == 16


def replay(gap):
    threshold = 2 / gap
    travel = min(first + 6 * max(0, floor((threshold - first) / 6) + 1) for first in (2, 4))
    entry_offset = 2 * (1 + gap) / (travel + 2)
    speed = entry_offset / 2
    assert gap / 2 < entry_offset < gap
    vertical_sign = 1 if travel % 6 == 2 else -1
    for t in range(1, travel):
        y = (1 + vertical_sign * t) % 6
        if y in (0, 3):
            x = 1 + t * speed
            assert 1 < x < 2
            if y == 3:
                assert x < 2 - gap
    bounce_time = 1 / speed
    assert 0 < bounce_time < travel and (1 + vertical_sign * bounce_time) % 3 != 0
    crossing = 4 - (1 + travel * speed)
    assert (1 + travel * vertical_sign) % 6 == 3
    assert crossing == 2 - gap + entry_offset and 2 - gap < crossing < 2
    assert crossing - 2 * speed == 2 - gap
    # The final open segment stays in the two incident cells of this column.
    assert {(1, -1), (1, 0)} <= UPPER and entry_offset < 1
    verify_geometry(gap)
    return travel, entry_offset


if __name__ == "__main__":
    sites = incidence(TILE)
    assert {p for p, n in sites.items() if n == 2} == {(1, 1), (3, -1)}
    assert max(sites.values()) == 3 and sites[(1, -1)] == 1
    upper_sites = incidence(UPPER)
    assert upper_sites[(1, 1)] == 4 and upper_sites[(1, -1)] == upper_sites[(1, 3)] == 1
    assert {p for p in sites if sites[p] == 1 and upper_sites[p] == 2} == {(0, 1), (2, 1)}
    for value in ("99/100", "2/3", "1/2", "1/3", "1/4", "1/101", "1/1000"):
        gap = Fraction(value)
        travel, entry = replay(gap)
        print(f"g={gap}  vertical travel={travel}  entry offset={entry}  walls=20")

    # Check prescribed rectangular witnesses, including a blocked equality case.
    for W, H, U, V, a, b, X, Y in (
        (1, 1, 4, 4, 2, 2, 2, 2),
        (2, 3, 6, 5, 3, 3, 3, 13),
        (1, 1, 6, 5, 3, 3, 3, 13),
    ):
        assert X % (2 * U) == a and Y % (2 * V) == b
        assert gcd(V * X, U * Y) < U * V
        assert gcd(H * X, W * Y) == gcd(H * gcd(a, 2 * U), W * gcd(b, 2 * V))
