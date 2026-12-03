"""Replay ten fixed singleton-support certificates in the 46-wall staircase."""
from math import gcd

SOURCE = (1, 1)
TARGET = (5, -3)
TILE = {(i, -i) for i in range(5)} | {(i + 1, -i) for i in range(4)}
ROOM = TILE | {(x, 1 - y) for x, y in TILE} | {(9 - x, y) for x, y in TILE}
CERTIFICATES = [
    ((2, -1), (3, -2), (-3, 2)),
    ((4, -3), (-15, 14), (-15, 14)),
    ((6, -3), (-71, 14), (71, 14)),
    ((4, -2), (5, -3), (-5, -3)),
    ((4, 4), (-15, 107), (15, 107)),
]


def incident_cells(point):
    x, y = point
    return {(x - i, y - j) for i in (0, 1) for j in (0, 1)} & ROOM


def first_lattice_hit(start, velocity):
    """Use integer crossing times and fold at the actual room walls."""
    x, y = start
    vx, vy = velocity
    a, b = abs(vx), abs(vy)
    assert a and b and gcd(a, b) == 1
    dx = 1 if vx > 0 else -1
    dy = 1 if vy > 0 else -1
    col, row = x - (dx < 0), y - (dy < 0)
    assert (col, row) in ROOM
    ix = iy = 1
    while (ix, iy) != (a, b):
        delta = ix * b - iy * a
        assert delta != 0, "A lattice vertex occurs before the endpoint"
        if delta < 0:
            ix += 1
            if (col + dx, row) in ROOM:
                col += dx
            else:
                dx = -dx
        else:
            iy += 1
            if (col, row + dy) in ROOM:
                row += dy
            else:
                dy = -dy
    return (col + (dx > 0), row + (dy > 0)), (dx * a, dy * b)


def check(corner, source_velocity, target_velocity):
    assert len(incident_cells(corner)) == 3
    left, left_velocity = first_lattice_hit(SOURCE, source_velocity)
    right, right_velocity = first_lattice_hit(TARGET, target_velocity)
    assert left == right == corner
    assert left_velocity == tuple(-v for v in right_velocity)
    print(f"{corner}  S {source_velocity}  T {target_velocity}  arrivals {left_velocity}, {right_velocity}")


def main():
    assert len(incident_cells(SOURCE)) == len(incident_cells(TARGET)) == 4
    # Reflection (x,y) -> (y+4,x-4) exchanges the marks.
    assert {(y + 4, x - 4) for x, y in ROOM} == ROOM
    corners = set()
    for corner, source_velocity, target_velocity in CERTIFICATES:
        x, y = corner
        partner = y + 4, x - 4
        check(corner, source_velocity, target_velocity)
        check(partner, target_velocity[::-1], source_velocity[::-1])
        corners.update((corner, partner))
    assert len(corners) == 10
    print("10 distinct singleton supports. Every fractional cover has weight at least 10.")


if __name__ == "__main__":
    main()
