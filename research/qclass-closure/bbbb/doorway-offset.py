"""Replay prescribed trajectories against the boundary of each assembled room."""

from fractions import Fraction as F
from math import floor
from pathlib import Path
import runpy

UPPER = runpy.run_path(str(Path(__file__).with_name("doorway-upper-leg.py")))["UPPER"]


def boundary(g, transpose):
    rects = [(0, 0, 2, 3)]
    for a, b in UPPER:
        x, y = a - 1, b + 1
        if transpose:
            x, y = y, x
        rects.append((2-g+x, 3+y, 3-g+x, 4+y))
    xs, ys = [sorted({r[k] for r in rects for k in (i, i+2)}) for i in (0, 1)]
    cells = {(i, j) for i, x in enumerate(xs[:-1]) for j, y in enumerate(ys[:-1])
             if any(a <= x < c and b <= y < d for a, b, c, d in rects)}
    walls = []
    for i, j in cells:
        for sign in (-1, 1):
            if (i+sign, j) not in cells:
                walls.append((0, xs[i+(sign == 1)], ys[j], ys[j+1]))
            if (i, j+sign) not in cells:
                walls.append((1, ys[j+(sign == 1)], xs[i], xs[i+1]))
    vertices = {(x, y) for x in xs for y in ys
                if all(any(axis == k and pos == (x, y)[k] and lo <= (y, x)[k] <= hi
                           for axis, pos, lo, hi in walls) for k in (0, 1))}
    assert len(vertices) == 20
    return walls


def trace(g, transpose, target, velocity, d, h, e, source=(1, 1), *, walls=None):
    if walls is None:
        walls = boundary(g, transpose)
    pt = tuple(map(F, source))
    t = 0
    doors = []
    upper_hits = []
    while t < d+h:
        dt = d+h-t
        normals = set()
        for axis, pos, lo, hi in walls:
            step = (pos-pt[axis])/velocity[axis]
            if 0 < step <= dt and lo <= pt[1-axis]+step*velocity[1-axis] <= hi:
                if step < dt:
                    dt = step
                    normals.clear()
                normals.add(axis)
        until_door = (3-pt[1])/velocity[1]
        if 0 < until_door <= dt:
            at_x = pt[0]+until_door*velocity[0]
            if 2-g < at_x < 2:
                doors.append((t+until_door, at_x))
        pt = tuple(x+dt*v for x, v in zip(pt, velocity))
        t += dt
        if normals:
            assert len(normals) == 1, ("corner", pt)
            axis = normals.pop()
            velocity = tuple(-v if k == axis else v for k, v in enumerate(velocity))
            if t > d:
                upper_hits.append(axis)
    assert pt == target, (pt, target)
    assert doors == [(d, 2-g+e)], doors
    return upper_hits


def sideways(g):
    d = min(first+6*max(0, floor((4/g-first)/6)+1) for first in (2, 4))
    delta = (1+g)/(d+4)
    speed = 1-delta
    sign_x = 1 if d % 4 == 2 else -1
    velocity = (sign_x*speed, F(1 if d % 6 == 2 else -1))
    assert trace(g, True, (4-g, 3), velocity, d, 4, 4*delta) == [1, 0, 1]
    return d


def original_room(g, target_x, height, h, slope):
    q = (3*slope/2).denominator
    period = 6*q
    for x in (1, -1):
        for first in (2, 4):
            for d0 in range(first, period, 6):
                theta = (x+d0*slope-2) % 4
                if theta <= F(2, q):
                    d = d0+period*max(0, floor((h*theta/g-d0)/period)+1)
                    delta = (theta+g)/(d+h)
                    velocity = (x*(slope-delta), F(1 if first == 2 else -1))
                    hits = trace(g, False, (2-g+target_x, 3+height), velocity, d, h, h*delta)
                    return d, hits
    raise AssertionError("missing lower launch phase")


def check_reference_cases():
    # Prescribe the reference clock and source phase to exercise both matching cases.
    r, g, h, period = F(214, 303), F(1, 5000), 4, 606
    for theta in (2*g, F(1, 101)):
        x = 2-2*r+theta
        b = g/2
        if theta <= 4*g:
            signed, d, start, first = -theta, period-2, -x, 4
        else:
            signed, first, start = theta, 2, x
            d = 2+period*max(0, floor((h*theta/(g-b)-2)/period)+1)
        delta = (signed+g-b)/(d+h)
        e = b+h*delta
        s = r-delta
        assert 0 < e < g and (start+d*s) % 4 == 2-g+e
        assert e+h*s == h*r+b
        for time in range(first, d, 6):
            assert abs((start+time*s) % 4-2) > g
        print("reference phase", signed, "lower travel", d)


if __name__ == "__main__":
    for v in ("99/100", "3/4", "2/3", "1/2", "1/3", "1/10", "1/101", "1/1000"):
        print("sideways", v, "lower travel", sideways(F(v)))
    for t, g in (("1/2", "1/101"), ("-1/2", "1/101"), ("-3/4", "1/50"),
                 ("-1/8", "1/1000"), ("7/8", "1/50")):
        offset = F(t)
        h = 2 if offset > 0 else 4
        slope = offset/2 if offset > 0 else 1+offset/4
        d, hits = original_room(F(g), offset, 2, h, slope)
        assert hits == ([] if offset > 0 else [0, 1, 0])
        print("seam", t, g, "lower travel", d)
    for y, t, slope in (("4/3", "0", "9/2"), ("3/2", "-1/2", "13/3"),
                        ("5/3", "-1/3", "23/5")):
        d, hits = original_room(F(1, 101), F(t), F(y), F(y), F(slope))
        assert 1 not in hits
        print("central row", y, t, "lower travel", d)
    check_reference_cases()
