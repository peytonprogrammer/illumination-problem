"""Exact billiard tracer for the eight-reflex two-arm chart (l1-minimal-ray.md).

Room bands (x range: y intervals):
  (-2,-1): (2,3),(8,9)   (-1,0): (1,3),(7,9)   (0,1): (1,4),(7,10)
  (1,1+L): (0,4),(6,10)  (1+L,9+L): (0,10)
S=(0,2), T=(0,8). Prescribed slope s=(3+8k)/(L+9), launch from S toward +x, upward.
All arithmetic uses Fractions. A hit at a polygon vertex is a blocked path.
"""
from fractions import Fraction as F
import math
import sys


def room(L):
    L = F(L)
    return [(-2, 2), (-1, 2), (-1, 1), (1, 1), (1, 0), (9 + L, 0), (9 + L, 10),
            (0, 10), (0, 9), (-2, 9), (-2, 8), (-1, 8), (-1, 7), (1, 7), (1, 6),
            (1 + L, 6), (1 + L, 4), (0, 4), (0, 3), (-2, 3)]


def point_in_polygon(p, V):
    # ray casting with exact arithmetic; p assumed not on boundary
    x, y = p
    inside = False
    n = len(V)
    for i in range(n):
        (x1, y1), (x2, y2) = V[i], V[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            xi = x1 + (y - y1) * (x2 - x1) / F(y2 - y1)
            if xi > x:
                inside = not inside
    return inside


def seg_point_dist2(a, b, p):
    (ax, ay), (bx, by), (px, py) = a, b, p
    dx, dy = bx - ax, by - ay
    t = ((px - ax) * dx + (py - ay) * dy) / F(dx * dx + dy * dy)
    t = min(max(t, F(0)), F(1))
    qx, qy = ax + t * dx, ay + t * dy
    return (px - qx) ** 2 + (py - qy) ** 2


def trace(L, s, S=(0, 2), T=(0, 8), max_bounces=100000):
    V = [(F(x), F(y)) for x, y in room(L)]
    E = [(V[i], V[(i + 1) % len(V)]) for i in range(len(V))]
    assert point_in_polygon((F(S[0]), F(S[1])), V) and point_in_polygon((F(T[0]), F(T[1])), V)
    p = (F(S[0]), F(S[1]))
    d = (F(1), F(s))
    Tp = (F(T[0]), F(T[1]))
    bounces, mind2, events = 0, None, []
    while bounces <= max_bounces:
        best = None
        for (a, b) in E:
            if a[0] == b[0]:  # vertical edge
                if d[0] == 0:
                    continue
                t = (a[0] - p[0]) / d[0]
                if t <= 0:
                    continue
                y = p[1] + t * d[1]
                lo, hi = sorted((a[1], b[1]))
                if lo <= y <= hi and (best is None or t < best[0]):
                    best = (t, 'v', (a[0], y), lo, hi)
            else:
                if d[1] == 0:
                    continue
                t = (a[1] - p[1]) / d[1]
                if t <= 0:
                    continue
                x = p[0] + t * d[0]
                lo, hi = sorted((a[0], b[0]))
                if lo <= x <= hi and (best is None or t < best[0]):
                    best = (t, 'h', (x, a[1]), lo, hi)
        t, kind, q, lo, hi = best
        # does T lie on the open segment p->q ?
        reachedT = False
        if d[0] != 0:
            tt = (Tp[0] - p[0]) / d[0]
            if 0 < tt <= t and p[1] + tt * d[1] == Tp[1]:
                reachedT = True
                q = Tp
        seg_d2 = min(seg_point_dist2(p, q, v) for v in V)
        mind2 = seg_d2 if mind2 is None else min(mind2, seg_d2)
        if reachedT:
            return dict(result='reaches T', bounces=bounces, mind=math.sqrt(mind2), events=events)
        if q in V:
            return dict(result='CORNER at (%s,%s)' % q, bounces=bounces, mind=0.0, events=events)
        events.append((kind, q))
        bounces += 1
        d = (-d[0], d[1]) if kind == 'v' else (d[0], -d[1])
        p = q
    return dict(result='no T within bounce cap', bounces=bounces, mind=math.sqrt(mind2), events=events)


def valid_ks(L):
    L = F(L)
    ks, k = [], 0
    while F(3 + 8 * k, 1) / (L + 9) <= F(5, 8):
        s = F(3 + 8 * k) / (L + 9)
        ks.append((k, s, F(1, 8) < s < F(5, 8)))
        k += 1
    return ks


if __name__ == '__main__':
    lengths = [1, 7, 8, 20, 101, 15]  # 15 = adversarial pick (k=0 slope is exactly 1/8)
    print('L | k | slope | in (1/8,5/8) | bounces | result | min corner distance | far-wall hit')
    for L in lengths:
        for k, s, ok in valid_ks(L):
            if not ok and not (s == F(1, 8) or s == F(5, 8)):
                continue
            r = trace(L, s)
            fw = [q for kind, q in r['events'] if kind == 'v' and q[0] == 9 + L]
            fws = ','.join('(%s,%s)' % q for q in fw)
            print('%s | %d | %s | %s | %d | %s | %.6f | %s' % (
                L, k, s, ok, r['bounces'], r['result'], r['mind'], fws))
        sys.stdout.flush()
