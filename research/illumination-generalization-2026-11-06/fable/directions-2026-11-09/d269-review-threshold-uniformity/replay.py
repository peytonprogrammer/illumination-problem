"""Independent exact replays for the d269 review of threshold-uniformity.md.

Each case builds one named 8052 room with fixed rational parameters, follows
the note's recipe to pick one slope, and traces that single ray with an
independent physical billiard on the 10-wall polygon. No scan over rays,
directions, words or room sizes.

Units: w = 1 (right chamber width), R = 1 (right chamber height).
"""
import sys
from fractions import Fraction as Fr
from math import floor

half = Fr(1, 2)


def rnd(x):
    """Nearest integer, ties toward -inf (any choice is fine for the note)."""
    return floor(x + half)


# ---------------------------------------------------------------- geometry
class Room:
    def __init__(s, b, c, a, t, h, alpha, rho=Fr(1, 100), split=Fr(1, 3),
                 xs=Fr(1, 7), ext=Fr(5)):
        s.b, s.c, s.a, s.t, s.h, s.alpha = b, c, a, t, h, alpha
        s.x0 = Fr(0); s.x1 = b + xs; s.x2 = s.x1 + c; s.x3 = s.x2 + 1
        s.x4 = s.x3 + ext
        s.y0 = Fr(0); s.y3 = Fr(1); s.y1 = 1 - h; s.y2 = s.y1 + split * h
        P = b * alpha + rho
        s.y4 = s.y1 + P
        s.S = (xs, s.y4 - rho)
        s.T = (s.x2 + a, t)
        assert s.y4 - rho > s.y3, "above-shoulder placement"
        assert 0 < t < s.y1 and 0 < a < 1
        V = [(s.x0, s.y1), (s.x2, s.y1), (s.x2, s.y0), (s.x3, s.y0),
             (s.x3, s.y2), (s.x4, s.y2), (s.x4, s.y3), (s.x1, s.y3),
             (s.x1, s.y4), (s.x0, s.y4)]
        s.V = set(V)
        s.E = [(V[k], V[(k + 1) % 10]) for k in range(10)]
        # every edge is axis parallel and consecutive edges alternate
        for (p, q), (q2, r) in zip(s.E, s.E[1:] + s.E[:1]):
            assert q == q2
            assert (p[0] == q[0]) != (q[0] == r[0])


def trace(room, slope, max_events=10**7):
    """Shoot from S with direction (1, -slope). Return a dict report."""
    x, y = room.S
    dx, dy = Fr(1), -slope
    Tx, Ty = room.T
    travel = Fr(0)
    cross1 = cross2 = 0
    side_contacts = 0
    side = [-1, -1]
    max_x = x
    for ev in range(max_events):
        best, kind = None, None
        for (p, q) in room.E:
            if p[0] == q[0]:  # vertical edge
                X = p[0]
                tt = (X - x) / dx
                if tt <= 0:
                    continue
                yy = y + tt * dy
                lo, hi = min(p[1], q[1]), max(p[1], q[1])
                if lo <= yy <= hi and (best is None or tt < best):
                    best, kind = tt, 'v'
            else:
                Y = p[1]
                if dy == 0:
                    continue
                tt = (Y - y) / dy
                if tt <= 0:
                    continue
                xx = x + tt * dx
                lo, hi = min(p[0], q[0]), max(p[0], q[0])
                if lo <= xx <= hi and (best is None or tt < best):
                    best, kind = tt, 'h'
        assert best is not None, "ray left the polygon"
        # does the segment pass through T?
        tt = (Tx - x) / dx
        if 0 < tt <= best and y + tt * dy == Ty:
            return dict(hit=True, travel=travel + tt, events=ev,
                        cross1=cross1, cross2=cross2, side=side_contacts,
                        max_x=max_x)
        nx, ny = x + best * dx, y + best * dy
        # gate crossings: count changes of the strict side of x1 and x2
        for k, X in enumerate((room.x1, room.x2)):
            if nx != X:
                sd = 1 if nx > X else -1
                if sd != side[k]:
                    if k == 0:
                        cross1 += 1
                    else:
                        cross2 += 1
                    side[k] = sd
        max_x = max(max_x, nx)
        travel += best
        x, y = nx, ny
        if (x, y) in room.V:
            return dict(hit=False, corner=(x, y), travel=travel, events=ev,
                        cross1=cross1, cross2=cross2)
        if kind == 'v':
            dx = -dx
            side_contacts += 1
        else:
            dy = -dy
    return dict(hit=False, timeout=True)


# ------------------------------------------------- the note's constructions
def large_denominator(room, p, q, pick=None):
    """Section 'Large denominator'. Returns slope and a log dict."""
    b, c, a, t, h, alpha = room.b, room.c, room.a, room.t, room.h, room.alpha
    s0 = Fr(p, q); Q = Fr(1, q); D = b + c
    assert p % 2 == 1 and q > 64 * b and h < Fr(1, 64 * q)
    assert abs(b * (s0 - alpha)) <= h / 8
    pinv = pow(p, -1, q)
    cand = []
    for Z in (1 - t, -(1 - t)):
        for sg in (1, -1):
            x = Z - sg * a * s0
            k = rnd(x / (2 * Q))
            r = x - 2 * Q * k
            if r == -Q:          # tie: both representatives are nearest
                k, r = k - 1, Q
            if 0 <= r <= Q:
                cand.append((Z, sg, k, r))
    if pick is not None:
        cand = [cd for cd in cand if pick(cd[3])]
    Z, sg, k, Delta = cand[0]
    J = (k * pinv) % q
    u = (2 * J + sg * a) % (2 * q)
    branch = None
    if Delta <= 16 * h:
        branch = 'small'
        alt = (2 * q - u) % (2 * q)
        if u > q:
            d = Delta
        else:
            Z, sg, u, d = -Z, -sg, alt, -Delta
        assert q < u < 2 * q
    else:
        j0 = (-pow(p, -1, 2 * q)) % (2 * q)
        if Delta <= Q - h:
            branch = 'large-keep'
            d = Delta
        else:
            dist = (u - j0) % (2 * q)
            if dist >= q:
                branch = 'large-boundary-keep'
                d = Delta
            else:
                branch = 'large-boundary-switch'
                Z, sg, u, d = -Z, -sg, (2 * j0 - u) % (2 * q), 2 * Q - Delta
        K = d / h
        lo = 2 * b * (K + 1)
        u = u + (floor((lo - u) / (2 * q)) + 1) * 2 * q
        assert lo < u < 2 * q + lo and u < q * (K - 1) / 2
    f = h + b * (s0 - alpha) + c * s0
    i = rnd((f + D * d / u) / (2 * h))
    e = (d - f + 2 * h * i) / (D + u)
    # checks of formula (1)
    assert abs(e - d / u) <= h / (D + u)
    F = f + D * e - 2 * h * i
    assert abs(F) < h
    E = h + b * (s0 - alpha) + b * e
    assert 0 < E < 2 * h
    s = s0 + e
    assert ((F + u * s) - Z) % 2 == 0
    assert ((u - sg * a) % 2) == 0
    return s, dict(branch=branch, Delta_over_Q=Delta / Q, d_over_h=d / h,
                   u=u, e_q_over_h=e * q / h, F_over_h=F / h, E_over_h=E / h,
                   i=i, Z=Z, sg=sg)


def half_period(room):
    """Section 'The half-period reference'."""
    b, c, a, t, h, alpha = room.b, room.c, room.a, room.t, room.h, room.alpha
    D = b + c
    assert abs(alpha - half) <= 256 * h
    if alpha >= half:
        sgn, al = 1, alpha
    else:
        sgn, al = -1, -alpha
    s0 = sgn * half
    ec = al - s0
    assert 0 <= ec <= 256 * h

    def Fraw(v):  # E + c s as a function of v
        e = ec + h * v / b
        return h * (1 + v) + c * (s0 + e)
    # seams where Fraw = (2i+1)h on 0<v<1
    slope_v = h + c * h / b
    seams = []
    lo_i = floor((Fraw(Fr(0)) / h - 1) / 2) + 1
    for ii in range(lo_i, lo_i + 3):
        v0 = ((2 * ii + 1) * h - Fraw(Fr(0))) / slope_v
        if 0 < v0 < 1:
            seams.append(v0)
    assert len(seams) <= 1
    if seams and seams[0] >= Fr(1, 8):
        v1, v2 = seams[0] - Fr(1, 64), seams[0]
        case = 'seam>=1/8'
    else:
        v1, v2 = Fr(63, 64), Fr(1)
        case = 'seam<1/8' if seams else 'no seam'
    vm = (v1 + v2) / 2
    i = floor((Fraw(vm) + h) / (2 * h))
    e1, e2 = ec + h * v1 / b, ec + h * v2 / b
    f1 = h + c * s0 - b * ec - 2 * h * i
    assert abs(f1) < 1100 * h and 0 < e1 < e2 < 257 * h
    # lower bound F/h + 4v/b - 1 > 0 on the subinterval
    for v in (v1, v2):
        Fv = f1 + D * (ec + h * v / b)
        assert -h <= Fv <= h
        assert (Fv + 4 * (ec + h * v / b) - h) / h >= Fv / h + 4 * v / b - 1
    d = t + a / 2
    ulo, uhi = (d - f1) / e2 - D, (d - f1) / e1 - D
    assert uhi - ulo > 8 and ulo > 4
    # progression u = 2J - sgn a, J odd  =>  u = 2 - sgn a mod 4
    base = 2 - sgn * a
    u1 = base + (floor((ulo - base) / 4) + 1) * 4
    picks = []
    for u in (u1, u1 + 4):
        assert ulo < u < uhi
        e = (d - f1) / (D + u)
        if f1 + D * e + 2 * e != 0:
            picks.append((u, e))
    u, e = picks[0]
    F = f1 + D * e
    v = (e - ec) * b / h
    assert v1 < v < v2 and -h < F < h
    assert F + 4 * e > h
    s = s0 + e
    return s, dict(case=case, seam=seams, u=u, d=d, F_over_h=F / h,
                   v=float(v), sgn=sgn, i=i)


def choose_reference(alpha, h):
    """Section 'Choosing the reference'. Returns (kind, p, q)."""
    N = floor(1 / (256 * h))
    assert N >= 1 / (512 * h)
    # last convergent with denominator <= N, or alpha itself
    num, den = alpha.numerator, alpha.denominator
    h0, h1, k0, k1 = 0, 1, 1, 0
    best = None
    while den:
        aa = num // den
        h0, h1 = h1, aa * h1 + h0
        k0, k1 = k1, aa * k1 + k0
        num, den = den, num - aa * den
        if k1 > N:
            break
        best = (h1, k1)
    p, q = best
    assert abs(alpha - Fr(p, q)) <= Fr(1, q * N)
    if Fr(p, q) == half:
        return 'half', p, q, N
    assert q > 32768
    if p % 2 == 0:
        q2 = next(x for x in range(N + 1, N + q + 1) if (p * x) % q == 1)
        assert N < q2 <= 2 * N
        p2 = (p * q2 - 1) // q
        assert p2 % 2 == 1 and p * q2 - p2 * q == 1
        assert abs(Fr(p2, q2) - alpha) <= Fr(2, q * N) <= 1024 * h / q < h / 32
        return 'large(adjusted)', p2, q2, N
    assert abs(Fr(p, q) - alpha) <= 1024 * h / q < h / 32
    return 'large', p, q, N


def report(name, room, s, info):
    r = trace(room, abs(s))
    ok = bool(r.get('hit') and r['cross1'] == 1 and r['cross2'] == 1
              and r['max_x'] <= room.x3)
    print(f"[{name}] info={info}")
    print(f"   replay: {r}")
    print(f"   {'PASS' if ok else 'FAIL'}: hit T, one crossing of each gate, "
          f"no extension entry, no return to passage")
    sys.stdout.flush()
    return ok
