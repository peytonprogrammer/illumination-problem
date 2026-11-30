#!/usr/bin/env python3
"""Exact rational ray replay for the R22 deformation x=1 -> x=1+eps.

Written from scratch for the d265 review. Only named rooms and named
directions are traced; there is no search.

R22 vertex cycle: manuscript.tex, equation (eq:vertices).
Usage: python3 r22_replay.py
"""
from fractions import Fraction as F

R22 = [(-1, -1), (0, -1), (0, -2), (1, -2), (1, -3), (2, -3),
       (2, -1), (1, -1), (1, 1), (3, 1), (3, 0), (5, 0),
       (5, 1), (4, 1), (4, 2), (3, 2), (3, 3), (1, 3),
       (1, 2), (0, 2), (0, 1), (-1, 1)]
S = (F(0), F(0))
T = (F(2), F(2))


def room(eps):
    return [(F(x) + (eps if x == 1 else 0), F(y)) for x, y in R22]


def edges(P):
    return [(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]


def check_room(P):
    E = edges(P)
    n = len(E)
    # orthogonal, nonzero, alternating
    for i, (a, b) in enumerate(E):
        assert (a[0] == b[0]) != (a[1] == b[1]), ("not axis-parallel", a, b)
        c, d = E[(i + 1) % n]
        assert (a[0] == b[0]) != (c[0] == d[0]), "consecutive edges parallel"
    # strictly simple: nonadjacent closed edges are disjoint
    def inter(e, f):
        (a, b), (c, d) = e, f
        x1, x2 = sorted((a[0], b[0])); y1, y2 = sorted((a[1], b[1]))
        u1, u2 = sorted((c[0], d[0])); v1, v2 = sorted((c[1], d[1]))
        return max(x1, u1) <= min(x2, u2) and max(y1, v1) <= min(y2, v2)
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            assert not inter(E[i], E[j]), ("self-contact", E[i], E[j])
    area = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1]
               for i in range(n)) / 2
    return n, area


def on_boundary(P, p):
    for a, b in edges(P):
        if min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and \
           min(a[1], b[1]) <= p[1] <= max(a[1], b[1]):
            return True
    return False


def inside(P, p):
    # ray cast to +x with half-open rule on vertical edges
    c = False
    for a, b in edges(P):
        if a[0] == b[0]:
            lo, hi = sorted((a[1], b[1]))
            if lo <= p[1] < hi and a[0] > p[0]:
                c = not c
    return c and not on_boundary(P, p)


def trace(P, src, d, tgt, maxlegs=50):
    """Follow the billiard ray. Return ('lit', legs) if it reaches tgt,
    ('corner', point, legs) if it hits a vertex, ('none', legs) otherwise."""
    V = set(P)
    p = src
    dx, dy = F(d[0]), F(d[1])
    log = []
    for leg in range(maxlegs):
        best = None
        for a, b in edges(P):
            if a[0] == b[0] and dx != 0:          # vertical wall
                t = (a[0] - p[0]) / dx
                if t > 0:
                    y = p[1] + t * dy
                    if min(a[1], b[1]) <= y <= max(a[1], b[1]):
                        if best is None or t < best[0]:
                            best = (t, (a[0], y), 'v')
            if a[1] == b[1] and dy != 0:          # horizontal wall
                t = (a[1] - p[1]) / dy
                if t > 0:
                    x = p[0] + t * dx
                    if min(a[0], b[0]) <= x <= max(a[0], b[0]):
                        if best is None or t < best[0]:
                            best = (t, (x, a[1]), 'h')
        t, q, kind = best
        # target strictly before the wall hit on this leg?
        tt = None
        if dx != 0:
            tt = (tgt[0] - p[0]) / dx
        elif dy != 0:
            tt = (tgt[1] - p[1]) / dy
        if tt is not None and 0 < tt < t and \
           p[0] + tt * dx == tgt[0] and p[1] + tt * dy == tgt[1]:
            log.append((p, tgt))
            return ('lit', log)
        # midpoint of the leg must be interior (sanity)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        assert inside(P, mid), ("leg leaves room", p, q)
        log.append((p, q))
        if q in V:
            return ('corner', q, log)
        # a point hit by both a vertical and a horizontal wall is a vertex,
        # already handled above; reflect
        if kind == 'v':
            dx = -dx
        else:
            dy = -dy
        p = q
    return ('none', log)


def fmt(p):
    return '(%s,%s)' % (p[0], p[1])


def main():
    for eps in [F(1, 4), F(1, 10), F(0), F(-1, 10), F(-1, 4),
                F(49, 100), F(-49, 100)]:
        P = room(eps)
        n, area = check_room(P)
        print('eps=%s  walls=%d  area=%s  S interior=%s  T interior=%s'
              % (eps, n, area, inside(P, S), inside(P, T)))
        for d in [(1, 1), (1, 2)]:
            r = trace(P, S, d, T)
            if r[0] == 'lit':
                print('   dir %s: LIT via %s' % (d, ' -> '.join(
                    [fmt(r[1][0][0])] + [fmt(q) for _, q in r[1]])))
            elif r[0] == 'corner':
                print('   dir %s: dies at corner %s after legs %s' % (
                    d, fmt(r[1]), ' -> '.join(
                        [fmt(r[2][0][0])] + [fmt(q) for _, q in r[2]])))
            else:
                print('   dir %s: no hit within 50 legs' % (d,))


if __name__ == '__main__':
    main()
