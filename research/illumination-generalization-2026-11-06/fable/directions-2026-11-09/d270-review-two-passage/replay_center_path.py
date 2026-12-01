"""Exact replay of the explicit center path in the d270 snapshot.

Named room: squares [0,2]^2, [3,5]x[0,2], [3,5]x[3,5]; horizontal passage
P = [2,3] x (1-a/2, 1+a/2); vertical passage Q = (4-b/2, 4+b/2) x [2,3].
Claim: for a=1/n, b=1/n^2, n even, the ray from S=(1,1) with direction
(1, 3n^2) reaches T=(4,4) after 3n^3+3n^2+1 smooth reflections.
All arithmetic uses Fraction. A ray that reaches a vertex dies.
"""
from fractions import Fraction as F
import sys


def room(n):
    a, b = F(1, n), F(1, n * n)
    V = [(0, 0), (2, 0), (2, 1 - a / 2), (3, 1 - a / 2), (3, 0), (5, 0),
         (5, 2), (4 + b / 2, 2), (4 + b / 2, 3), (5, 3), (5, 5), (3, 5),
         (3, 3), (4 - b / 2, 3), (4 - b / 2, 2), (3, 2), (3, 1 + a / 2),
         (2, 1 + a / 2), (2, 2), (0, 2)]
    return a, b, [(F(x), F(y)) for x, y in V]


def check_polygon(V):
    m = len(V)
    E = [(V[i], V[(i + 1) % m]) for i in range(m)]
    for (p, q) in E:
        assert (p[0] == q[0]) != (p[1] == q[1]), "edge not axial"
    for i in range(m):
        d1 = (E[i][0][0] == E[i][1][0])
        d2 = (E[(i + 1) % m][0][0] == E[(i + 1) % m][1][0])
        assert d1 != d2, "consecutive edges not alternating"
    # nonadjacent closed edges disjoint
    def boxes_meet(e, f):
        (x1, y1), (x2, y2) = e
        (u1, v1), (u2, v2) = f
        return (max(min(x1, x2), min(u1, u2)) <= min(max(x1, x2), max(u1, u2)) and
                max(min(y1, y2), min(v1, v2)) <= min(max(y1, y2), max(v1, v2)))
    for i in range(m):
        for j in range(i + 1, m):
            if j == i + 1 or (i == 0 and j == m - 1):
                continue
            assert not boxes_meet(E[i], E[j]), ("touching edges", i, j)
    area2 = sum(V[i][0] * V[(i + 1) % m][1] - V[(i + 1) % m][0] * V[i][1] for i in range(m))
    assert area2 > 0, "not counterclockwise"
    return E


def inside(V, p):
    # strict interior test by ray casting to the right at a generic height
    x, y = p
    E = [(V[i], V[(i + 1) % len(V)]) for i in range(len(V))]
    for (s, t) in E:
        if s[0] == t[0] == x and min(s[1], t[1]) <= y <= max(s[1], t[1]):
            return False
        if s[1] == t[1] == y and min(s[0], t[0]) <= x <= max(s[0], t[0]):
            return False
    c = 0
    for (s, t) in E:
        if s[0] == t[0] and s[0] > x and min(s[1], t[1]) < y < max(s[1], t[1]):
            c += 1
        if s[0] == t[0] and s[0] > x and y in (s[1], t[1]):
            raise ValueError("nongeneric interior test")
    return c % 2 == 1


def trace(V, E, S, T, d, max_ref):
    p = S
    dx, dy = F(d[0]), F(d[1])
    refl = []  # (point, wall index)
    crossings = []
    verts = set(V)
    for _ in range(max_ref + 1):
        best, bi = None, None
        for i, ((x1, y1), (x2, y2)) in enumerate(E):
            if x1 == x2:  # vertical edge
                if dx == 0:
                    continue
                t = (x1 - p[0]) / dx
                if t <= 0:
                    continue
                y = p[1] + t * dy
                if min(y1, y2) <= y <= max(y1, y2) and (best is None or t < best):
                    best, bi = t, i
            else:
                if dy == 0:
                    continue
                t = (y1 - p[1]) / dy
                if t <= 0:
                    continue
                x = p[0] + t * dx
                if min(x1, x2) <= x <= max(x1, x2) and (best is None or t < best):
                    best, bi = t, i
        assert best is not None
        # target on this leg?
        if dx != 0:
            tt = (T[0] - p[0]) / dx
        else:
            tt = (T[1] - p[1]) / dy
        if 0 < tt <= best and p[0] + tt * dx == T[0] and p[1] + tt * dy == T[1]:
            # record mouth crossings on this final leg too
            crossings += mouth_crossings(p, (T[0], T[1]))
            return "HIT", refl, crossings
        q = (p[0] + best * dx, p[1] + best * dy)
        crossings += mouth_crossings(p, q)
        if q in verts:
            return ("DIED at vertex", q), refl, crossings
        (x1, y1), (x2, y2) = E[bi]
        if x1 == x2:
            dx = -dx
        else:
            dy = -dy
        refl.append((q, bi))
        p = q
    return "BUDGET", refl, crossings


MOUTHS = None


def mouth_crossings(p, q):
    out = []
    for name, axis, level, lo, hi in MOUTHS:
        if axis == "x":
            if (p[0] - level) * (q[0] - level) < 0:
                t = (level - p[0]) / (q[0] - p[0])
                y = p[1] + t * (q[1] - p[1])
                if lo <= y <= hi:
                    out.append((name, y, min(y - lo, hi - y)))
        else:
            if (p[1] - level) * (q[1] - level) < 0:
                t = (level - p[1]) / (q[1] - p[1])
                x = p[0] + t * (q[0] - p[0])
                if lo <= x <= hi:
                    out.append((name, x, min(x - lo, hi - x)))
    return out


def run(n):
    global MOUTHS
    a, b, V = room(n)
    E = check_polygon(V)
    S, T = (F(1), F(1)), (F(4), F(4))
    assert inside(V, S) and inside(V, T)
    MOUTHS = [("P-left x=2", "x", F(2), 1 - a / 2, 1 + a / 2),
              ("P-right x=3", "x", F(3), 1 - a / 2, 1 + a / 2),
              ("Q-bottom y=2", "y", F(2), 4 - b / 2, 4 + b / 2),
              ("Q-top y=3", "y", F(3), 4 - b / 2, 4 + b / 2)]
    s = 3 * n * n
    claimed = 3 * n ** 3 + 3 * n ** 2 + 1
    status, refl, cr = trace(V, E, S, T, (1, s), claimed + 5)
    # region counts
    def region(pt):
        x, y = pt
        if x <= 2 and y <= 2 and not (x == 2 and 1 - a / 2 < y < 1 + a / 2):
            return "square1"
        if 2 <= x <= 3 and 1 - a / 2 <= y <= 1 + a / 2:
            return "P"
        if 3 <= x <= 5 and y <= 2:
            return "square2"
        if 2 <= y <= 3:
            return "Q"
        return "square3"
    counts = {}
    for q, _ in refl:
        r = region(q)
        counts[r] = counts.get(r, 0) + 1
    w = F(1, s)
    print(f"n={n} a={a} b={b} slope={s} status={status}")
    print(f"  reflections={len(refl)} claimed={claimed} match={len(refl) == claimed}")
    print(f"  by region: {counts}; expected square1={s//2} P={3*n**3} square2={s//2} Q=1 square3=0")
    for name, coord, clr in cr:
        print(f"  crossing {name} at {coord} (lip clearance {clr}, half-width {'a' if 'P' in name else 'b'}/2)")
    qref = [q for q, _ in refl if region(q) == "Q"]
    print(f"  Q reflection points: {qref}; expected (4+3w/2, 5/2) = {(4 + 3 * w / 2, F(5, 2))}")
    ok = (status == "HIT" and len(refl) == claimed and
          counts.get("square1") == s // 2 and counts.get("P") == 3 * n ** 3 and
          counts.get("square2") == s // 2 and counts.get("Q") == 1 and
          [c[1] for c in cr] == [1, 1, 4 + w, 4 + w] and
          qref == [(4 + 3 * w / 2, F(5, 2))])
    print(f"  ALL CLAIMS OK: {ok}")
    return ok


if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1:]] or [2, 4, 6]
    res = [run(n) for n in ns]
    print("SUMMARY", dict(zip(ns, res)))
