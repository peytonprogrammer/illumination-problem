"""Independent replay for the d263 mask-8052 one-pass obstruction.

Exact integer sweep, full period in the slope numerator n (slope n/D per unit of
sweep travel; every one-pass chord between lattice points has this form).
Each strip is (lo, hi, travel). At a gate between strips A and B the physical
crossing must lie in [max(lo), min(hi)]; an endpoint is allowed only when both
strips share it (straight wall), otherwise it is a reflex corner and the ray dies.
Usage: review_8052.py   (rooms are hard-coded: named rooms only)"""
import sys
from math import lcm, gcd
sys.path.insert(0, '../d238-w10-theorem')
import onepass  # noqa: E402  (cross-check only, not modified)


def fold(pos, vel, lo, hi, t, den):
    W = (hi - lo) * den
    q = pos - lo * den + vel * t
    m = q % (2 * W)
    if (q // W) % 2:
        vel = -vel
    return lo * den + (m if m <= W else 2 * W - m), vel


def gate_ok(pos, A, B, den):
    lo, hi = max(A[0], B[0]), min(A[1], B[1])
    if pos < lo * den or pos > hi * den:
        return False                      # hits the horizontal (resp. vertical) wall: not one-pass
    if pos == lo * den and A[0] != B[0]:
        return False                      # reflex corner
    if pos == hi * den and A[1] != B[1]:
        return False
    return True


def sweep(strips, start, target, n, den, trace=False):
    pos, vel, out = start * den, n, []
    for i, (lo, hi, t) in enumerate(strips):
        pos, vel = fold(pos, vel, lo, hi, t, den)
        out.append(pos)
        if i + 1 < len(strips) and not gate_ok(pos, strips[i], strips[i + 1], den):
            return (False, i, out) if trace else False
    ok = pos == target * den
    return (ok, len(strips), out) if trace else ok


def full_list(strips, start, target):
    den = sum(t for _, _, t in strips)
    P = 2 * den * lcm(*[hi - lo for lo, hi, _ in strips])
    hits, passed = [], [0] * (len(strips) + 1)
    best = None
    for n in range(P):
        ok, k, out = sweep(strips, start, target, n, den, trace=True)
        passed[k] += 1
        if k == len(strips):
            d = abs(out[-1] - target * den)
            if best is None or d < best[0]:
                best = (d, n, out[-1])
        if ok:
            hits.append(n)
    # periodicity sanity: n and n+P, n-P give the same verdict on a few n
    for n in list(range(0, P, max(1, P // 7)))[:7] + hits[:3]:
        assert sweep(strips, start, target, n, den) == sweep(strips, start, target, n + P, den) \
            == sweep(strips, start, target, n - P, den)
    return den, P, hits, passed, best


def room8052(xs, ys, S, T):
    x0, x1, x2, x3, x4 = xs
    y0, y1, y2, y3, y4 = ys
    # vertical sweep: descend from S (top row) to T (bottom row)
    v = [(x0, x1, S[1] - y3), (x0, x4, y3 - y2), (x0, x3, y2 - y1), (x2, x3, y1 - T[1])]
    # horizontal sweep: leftward from T (column x2..x3) to S (column x0..x1); positions are heights
    h = [(y0, y3, T[0] - x2), (y1, y3, x2 - x1), (y1, y4, x1 - S[0])]
    return v, (S[0], T[0]), h, (T[1], S[1])


def polygon(xs, ys):
    x0, x1, x2, x3, x4 = xs
    y0, y1, y2, y3, y4 = ys
    return [(x0, y4), (x0, y1), (x2, y1), (x2, y0), (x3, y0), (x3, y2), (x4, y2), (x4, y3), (x1, y3), (x1, y4)]


def word(P):
    n, w = len(P), ''
    area2 = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))
    assert area2 > 0, 'expect counter-clockwise'
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        assert cr != 0
        w += 'L' if cr > 0 else 'R'
    return w


def simple(P):
    """Strict simplicity for an axis-parallel polygon: alternating H/V edges,
    no two non-adjacent edges share a point, no collinear adjacent edges."""
    n = len(P)
    E = [(P[i], P[(i + 1) % n]) for i in range(n)]
    for i, (a, b) in enumerate(E):
        assert (a[0] == b[0]) != (a[1] == b[1])
    def meet(e, f):
        (a, b), (c, d) = e, f
        bx = (max(min(a[0], b[0]), min(c[0], d[0])), min(max(a[0], b[0]), max(c[0], d[0])))
        by = (max(min(a[1], b[1]), min(c[1], d[1])), min(max(a[1], b[1]), max(c[1], d[1])))
        return bx[0] <= bx[1] and by[0] <= by[1]
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            if meet(E[i], E[j]):
                return False
    return all((E[i][0][0] == E[i][1][0]) != (E[(i + 1) % n][0][0] == E[(i + 1) % n][1][0]) for i in range(n))


def mask_of(xs, ys):
    cells = 0
    P = polygon(xs, ys)
    for j in range(4):
        for i in range(4):
            cx2, cy2 = xs[i] + xs[i + 1], ys[j] + ys[j + 1]   # doubled centre
            inside = False                                     # ray cast to the right
            for k in range(len(P)):
                (ax, ay), (bx, by) = P[k], P[(k + 1) % len(P)]
                if ax == bx and min(ay, by) * 2 < cy2 < max(ay, by) * 2 and ax * 2 > cx2:
                    inside = not inside
            if inside:
                cells |= 1 << (i + 4 * j)
    return cells


def rank(v, levels):
    for i, l in enumerate(levels):
        if v == l:
            return 2 * i
        if i + 1 < len(levels) and l < v < levels[i + 1]:
            return 2 * i + 1


def report(name, xs, ys, S, T):
    print(f'== {name}: x-levels {xs} y-levels {ys} S={S} T={T}')
    P = polygon(xs, ys)
    print('   walls', len(P), 'word', word(P), 'strictly simple', simple(P), 'mask', mask_of(xs, ys))
    W = word(P)
    print('   word is a rotation of LLLRLLRLLR:', W in ('LLLRLLRLLR' * 2))
    print('   rank S', (rank(S[0], xs), rank(S[1], ys)), 'rank T', (rank(T[0], xs), rank(T[1], ys)))
    v, (sv, tv), h, (sh, th) = room8052(xs, ys, S, T)
    for label, strips, s, t in (('vertical  ', v, sv, tv), ('horizontal', h, sh, th)):
        den, Pd, hits, passed, best = full_list(strips, s, t)
        print(f'   {label} strips {strips} D={den} period {Pd} hits {len(hits)} {hits[:6]}')
        print(f'      died at gate 1,2: {passed[0]},{passed[1]}; reached last strip {passed[len(strips)]};'
              f' closest final pos {None if best is None else (best[2] / den, "n", best[1])}')
    return v, h


if __name__ == '__main__':
    # 1. positive control: exact control room of the 8052 gate note (expects lambda=10, n=60)
    xs, ys, S, T = (0, 2, 4, 10, 15), (0, 2, 3, 6, 8), (1, 7), (7, 1)
    v, _ = report('gate-note control', xs, ys, S, T)
    print('   control n=60 trace', sweep(v, 1, 7, 60, 6, trace=True))
    # 2. cross-check generic sweep against onepass.lists on named mask-761 rooms R1, R4 (d259 review)
    for name, p in (('R1', (4, 5, 9, 1, 4, 1, 2, 1, 8, 1, 3)), ('R4', (2, 6, 9, 1, 5, 1, 3, 1, 8, 2, 4))):
        (Pv, vh), (Ph, hh), (vs, hs, D, Dh) = onepass.lists(*p)
        w, u, V, q, hh_, d, f, x, z, a, b = p
        mv = [n for n in range(Pv) if sweep([(lo, hi, t) for lo, hi, t, _ in vs], x, z, n, D)]
        mh = [n for n in range(Ph) if sweep([(lo, hi, t) for lo, hi, t, _ in hs], hh_ - b, hh_ + d + a, n, Dh)]
        print(f'== onepass.py cross-check {name}: vertical {len(vh)} vs {len(mv)} equal {vh == mv};'
              f' horizontal {len(hh)} vs {len(mh)} equal {hh == mh}')
    # 3. the d263 family, m = 2, 3, 4
    for m in (2, 3, 4):
        H, e = 4 * m, 4 * m - 1
        report(f'm={m}', (0, 2, 16, 32, 32 * e), (0, 15 * H, 15 * H + 1, 16 * H, 31 * H), (1, 23 * H), (17, 15 * H - m))
