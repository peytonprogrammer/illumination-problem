"""Independent review checks for mask761-proof.snapshot.md.

Named rooms only (5), exact integers and Fractions, no parameter search.
Run: /tmp/illum-smt/bin/python -B review_checks.py > review_checks.log
"""
import sys, time, random, re
from fractions import Fraction as Fr
from math import floor, ceil
from pathlib import Path

HERE = Path(__file__).resolve().parent
D238 = HERE.parent / 'd238-w10-theorem'
sys.path.insert(0, str(D238))
import onepass
import verify_761

T0 = time.process_time()
FAIL = []
def log(*a): print(*a, flush=True)
def check(ok, msg):
    log(('  PASS ' if ok else '  FAIL ') + msg)
    if not ok: FAIL.append(msg)

# ------------------------------------------------ verbatim from d170/d172 checks.py
def trace(P, A, B, maxrefl=10**6):
    n = len(P)
    hw = [(P[i], P[(i + 1) % n]) for i in range(n) if P[i][1] == P[(i + 1) % n][1]]
    vw = [(P[i], P[(i + 1) % n]) for i in range(n) if P[i][0] == P[(i + 1) % n][0]]
    V = {(Fr(a), Fr(b)) for a, b in P}
    X, Y = Fr(A[0]), Fr(A[1])
    vx, vy = Fr(B[0]) - X, Fr(B[1]) - Y
    tau, contacts = Fr(1), []
    for _ in range(maxrefl):
        best = None
        if vx:
            for a, b in vw:
                t = (a[0] - X) / vx
                if t > 0 and (best is None or t < best[0]) and min(a[1], b[1]) <= Y + vy * t <= max(a[1], b[1]):
                    best = (t, 'v')
        if vy:
            for a, b in hw:
                t = (a[1] - Y) / vy
                if t > 0 and (best is None or t < best[0]) and min(a[0], b[0]) <= X + vx * t <= max(a[0], b[0]):
                    best = (t, 'h')
        if best is None or best[0] > tau:
            return 'end', (X + vx * tau, Y + vy * tau), contacts
        t, kind = best
        X, Y = X + vx * t, Y + vy * t
        if best[0] == tau:
            return 'wall-end', (X, Y), contacts
        tau -= t
        if (X, Y) in V:
            return 'corner', (X, Y), contacts
        contacts.append(((X, Y), kind))
        if kind == 'v': vx = -vx
        else: vy = -vy
    return 'limit', (X, Y), contacts

# ------------------------------------------------ room and proof formulas
def polygon(w, u, V, q, h, d, f):
    return [(0, -q), (w, -q), (w, 0), (V, 0), (V, h), (u, h), (u, h + d),
            (w, h + d), (w, h + d + f), (0, h + d + f)]

def gates(w, u, x, z, a, d, b, i, k, sg):
    """Proof's DE, DF (snapshot 'Gate coordinates')."""
    L, D = d + b, a + d + b
    s = sg * x + 2 * k * w
    return L * s + a * (z + 2 * u * i), b * s + (a + d) * z - 2 * b * u * i, D

def gates_geom(w, u, x, z, a, d, b, i, k, sg):
    """My own derivation: straight line from s to z+2ui over travel D."""
    D = a + d + b
    s = Fr(sg * x + 2 * k * w); tgt = Fr(z + 2 * u * i)
    pos = lambda t: s + (tgt - s) * Fr(t, D)
    return pos(a) * D, (pos(a + d) - 2 * u * i) * D, D

def vhit(w, u, x, z, a, d, b, i, k, sg):
    DE, DF, D = gates(w, u, x, z, a, d, b, i, k, sg)
    return abs(DE) < w * D and abs(DF) < u * D

def hloc(R):
    w, u, V, q, h, d, f, x, z, a, b = R
    U = h + d
    return (h, U, h - b, U + a, z - u, u - w, w - x)

def hhit_loc(wl, ul, xl, zl, al, dl, bl, i, k, sg):
    DE, DF, D = gates(wl, ul, xl, zl, al, dl, bl, i, k, sg)
    return abs(DE) < wl * D and 0 < DF < ul * D

def vel(w, u, x, z, a, d, b, i, k, sg):
    """Physical start velocity numerator (per travel D) for witness (i,k,sg)."""
    return sg * (z + 2 * u * i - 2 * k * w) - x

def vsweep(R, n):
    w, u, V, q, h, d, f, x, z, a, b = R
    segs = [(0, w, a, {w}), (0, u, d, {u}), (0, V, b, set())]
    return onepass.sweep(segs, x, z, n, a + d + b)

def hsweep(R, n):
    w, u, V, q, h, d, f, x, z, a, b = R
    segs = [(0, h, z - u, {h}), (0, h + d, u - w, {0, h + d}), (-q, h + d + f, w - x, set())]
    return onepass.sweep(segs, h - b, h + d + a, n, z - x)

def vtrace(R, n):
    w, u, V, q, h, d, f, x, z, a, b = R
    D = a + d + b
    S = (x, h + d + a)
    res, end, cont = trace(polygon(w, u, V, q, h, d, f), S, (x + n, h + d + a - D))
    return res == 'end' and end == (z, h - b), res, len(cont)

def htrace(R, n):
    w, u, V, q, h, d, f, x, z, a, b = R
    Dh = z - x
    T = (z, h - b)
    res, end, cont = trace(polygon(w, u, V, q, h, d, f), T, (z - Dh, h - b + n))
    return res == 'end' and end == (x, h + d + a), res, len(cont)

def ineqs(R):
    w, u, V, q, h, d, f, x, z, a, b = R
    L = d + b; Lp, bp, dp, Dp = u - x, w - x, u - w, z - x
    return dict(I1=w * b > u * d, I2=a < L, I3=Dp <= 2 * Lp, I4=dp <= 3 * bp)

ROOMS = {
    # (w, u, V, q, h, d, f, x, z, a, b)
    'R1 all four hold': (4, 5, 9, 1, 4, 1, 2, 1, 8, 1, 3),
    'R2 Astra t10-pyramid-2 candidate (I3 fails)': (24, 30, 1800, 2, 16, 5, 6, 1, 90, 4, 15),
    'R3 all four hold, I3 and I4 at equality': (3, 9, 20, 1, 5, 1, 5, 1, 17, 4, 4),
    'R4 only I4 fails': (2, 6, 9, 1, 5, 1, 3, 1, 8, 2, 4),
    'R5 only I2 fails': (4, 5, 9, 1, 4, 1, 6, 1, 8, 5, 3),
}
WIT = verify_761.witnesses
log('Witnesses from verify_761.py:', WIT)
check(WIT == [(0, k, 1) for k in (-5, -4, -3, -2)] + [(i, k, -1) for i in (0, 1) for k in (-1, 0)],
      'witness list matches the snapshot text')

# ------------------------------------------------ 1. gate formulas
log('\n== 1. Gate formulas ==')
rng = random.Random(761)
ok = True
for _ in range(2000):
    w, u, x, z, a, d, b = [Fr(rng.randint(1, 50), rng.randint(1, 7)) for _ in range(7)]
    i, k, sg = rng.randint(-6, 6), rng.randint(-6, 6), rng.choice((1, -1))
    g1 = gates(w, u, x, z, a, d, b, i, k, sg); L, D = d + b, a + d + b
    s = sg * x + 2 * k * w; tgt = z + 2 * u * i
    E1 = (s + (tgt - s) * a / D) * D; F1 = (s + (tgt - s) * (a + d) / D - 2 * u * i) * D
    R_ = (d * z - 2 * u * b * i) / L
    ok &= (g1[0], g1[1]) == (E1, F1) and F1 / D == R_ + b * (E1 / D) / L
check(ok, 'DE, DF and F = R + bE/L match the straight-line interpolation at 2000 rational points')

for name, R in ROOMS.items():
    w, u, V, q, h, d, f, x, z, a, b = R
    log(f'-- {name}: {R}  ineqs {ineqs(R)}')
    small = name.split()[0] != 'R2'
    loc = hloc(R)
    if small:
        (Pv, vh), (Ph, hh), _ = onepass.lists(*R)
        vh, hh = set(vh), set(hh)
        log(f'   onepass: vertical {len(vh)}/{Pv}, horizontal {len(hh)}/{Ph}')
    nv = nh = bad = 0; tr = 0
    for i in range(-8, 9):
        for k in range(-8, 9):
            for sg in (1, -1):
                if vhit(w, u, x, z, a, d, b, i, k, sg):
                    n = vel(w, u, x, z, a, d, b, i, k, sg); nv += 1
                    good = vsweep(R, n) and (not small or n % Pv in vh)
                    if small and tr < 6:
                        t_ok, res, nc = vtrace(R, n); tr += 1; good &= t_ok
                    bad += not good
                if hhit_loc(*loc, i, k, sg):
                    n = vel(*loc, i, k, sg); nh += 1
                    good = hsweep(R, n) and (not small or n % Ph in hh)
                    if small and tr < 12:
                        t_ok, res, nc = htrace(R, n); tr += 1; good &= t_ok
                    bad += not good
    check(bad == 0 and (nv + nh) > 0,
          f'{name.split()[0]}: {nv} vertical and {nh} horizontal formula hits (|i|,|k|<=8) all confirmed by onepass.sweep'
          + (' and the full list; first 12 also by the d170 polygon tracer' if small else ''))

# ------------------------------------------------ 2. arguments (1)-(4) as constructions
log('\n== 2. Constructions of the four necessary inequalities ==')
def nearest(qv): return floor(qv + Fr(1, 2))

def arg1(R):
    w, u, V, q, h, d, f, x, z, a, b = R; L, D = d + b, a + d + b
    i = nearest(Fr(d * z, 2 * u * b))
    for sg in (1, -1):
        E0 = Fr(L * sg * x + a * (z + 2 * u * i), D); k = nearest(-E0 / Fr(2 * w * L, D))
        yield i, k, sg

def arg2(R):
    w, u, V, q, h, d, f, x, z, a, b = R; L, D = d + b, a + d + b
    i = nearest(Fr(d * z, 2 * u * b)); Rv = Fr(d * z - 2 * u * b * i, L)
    lo = max(Fr(-w), -(u + Rv) * L / b); hi = min(Fr(w), (u - Rv) * L / b)
    check(hi - lo > w, f'   arg2 interval length {hi-lo} > w={w}')
    for sg in (1, -1):
        E0 = Fr(L * sg * x + a * (z + 2 * u * i), D); sp = Fr(2 * w * L, D)
        k = floor((lo - E0) / sp) + 1
        yield i, k, sg

def arg3(R):
    wl, ul, xl, zl, al, dl, bl = hloc(R); L, D = dl + bl, al + dl + bl
    i = floor(Fr(dl * zl, 2 * ul * bl)) if dl >= bl else 0
    Rv = Fr(dl * zl - 2 * ul * bl * i, L)
    check(0 <= Rv <= ul, f'   arg3 R\'={Rv} in [0,U={ul}]')
    lo = max(Fr(-wl), -Rv * L / bl); hi = min(Fr(wl), (ul - Rv) * L / bl)
    check(hi - lo >= wl, f'   arg3 clipped interval length {hi-lo} >= h={wl}')
    for sg in (1, -1):
        E0 = Fr(L * sg * xl + al * (zl + 2 * ul * i), D); sp = Fr(2 * wl * L, D)
        k = floor((lo - E0) / sp) + 1
        yield i, k, sg

def arg4(R):
    wl, ul, xl, zl, al, dl, bl = hloc(R); L, D = dl + bl, al + dl + bl
    i = nearest((Fr(dl * zl) - Fr(ul * L, 2)) / (2 * ul * bl))
    for sg in (1, -1):
        E0 = Fr(L * sg * xl + al * (zl + 2 * ul * i), D); k = nearest(-E0 / Fr(2 * wl * L, D))
        yield i, k, sg

def run_arg(name, R, gen, axis):
    loc = hloc(R); w, u, V, q, h, d, f, x, z, a, b = R
    for i, k, sg in gen(R):
        if axis == 'v':
            hit = vhit(w, u, x, z, a, d, b, i, k, sg); n = vel(w, u, x, z, a, d, b, i, k, sg)
            sw = vsweep(R, n); tr = vtrace(R, n)[0] if name != 'R2' else None
        else:
            hit = hhit_loc(*loc, i, k, sg); n = vel(*loc, i, k, sg)
            sw = hsweep(R, n); tr = htrace(R, n)[0] if name != 'R2' else None
        check(hit and sw and tr is not False,
              f'{name} {gen.__name__} {axis}: (i,k,sg)=({i},{k},{sg}) n={n} strict={hit} sweep={sw} trace={tr}')

# I1 construction in a named room with wb <= ud
R6 = (2, 4, 6, 1, 3, 1, 2, 1, 5, 1, 2)   # wb=4 <= ud=4
log(f'-- R6 (wb <= ud, for arg1): {R6} ineqs {ineqs(R6)}')
run_arg('R6', R6, arg1, 'v')
run_arg('R5', ROOMS['R5 only I2 fails'], arg2, 'v')
run_arg('R2', ROOMS['R2 Astra t10-pyramid-2 candidate (I3 fails)'], arg3, 'h')
run_arg('R4', ROOMS['R4 only I4 fails'], arg4, 'h')

# ------------------------------------------------ 3. witnesses in rooms where all four hold
log('\n== 3. Eight witnesses in rooms satisfying all four inequalities ==')
for name in ('R1 all four hold', 'R3 all four hold, I3 and I4 at equality'):
    R = ROOMS[name]; w, u, V, q, h, d, f, x, z, a, b = R
    passing = [t for t in WIT if vhit(w, u, x, z, a, d, b, *t)]
    allok = all(vsweep(R, vel(w, u, x, z, a, d, b, *t)) and vtrace(R, vel(w, u, x, z, a, d, b, *t))[0] for t in passing)
    check(passing and allok, f'{name.split()[0]}: passing witnesses {passing}, each confirmed by sweep and polygon trace')

# ------------------------------------------------ 4. SMT encoding
log('\n== 4. SMT encoding ==')
text = verify_761.model()
check(text == (D238 / 'mask761.smt2').read_text(), 'verify_761.model() reproduces mask761.smt2 byte for byte')

def evalpoly(p, X, Y): return p(X, Y)
ass = [
    (lambda X, Y: (X[0] + X[1]) * Y[2] - sum(X[:3]) * Y[1]),
    (lambda X, Y: sum(X[:3]) * (Y[1] + Y[2] - Y[0])),
    (lambda X, Y: (3 * X[1] - X[2]) * Y[2])] + [
    (lambda X, Y, j=j: (X[1] + X[2] - X[3]) * Y[j]) for j in range(4)]
polys = list(ass)
for t in WIT:
    for m in range(4):
        polys.append(lambda X, Y, t=t, m=m: verify_761.tests(X, Y, *t)[m])
def coeffs(p):
    return [[p([int(r == i) for i in range(4)], [int(c == j) for j in range(4)]) for c in range(4)] for r in range(4)]
bil = True
for p in polys:
    C = coeffs(p)
    for _ in range(50):
        X = [rng.randint(-20, 20) for _ in range(4)]; Y = [rng.randint(-20, 20) for _ in range(4)]
        bil &= p(X, Y) == sum(C[r][c] * X[r] * Y[c] for r in range(4) for c in range(4))
check(bil, f'all {len(polys)} polynomials are exactly bilinear (unit-vector coefficients reproduce 50 random integer points each)')

# meaning of each assumption in room variables
okm = True
for _ in range(500):
    x, w, u, z = sorted(rng.sample(range(1, 200), 4)); a, d, b = [rng.randint(1, 60) for _ in range(3)]; h = b + rng.randint(1, 30)
    X = (x, w - x, u - w, z - u); Y = (a, d, b, h - b)
    L = d + b; Lp, bp, dp, Dp = u - x, w - x, u - w, z - x
    okm &= (ass[0](X, Y) > 0) == (w * b > u * d)
    okm &= (ass[1](X, Y) > 0) == (a < L)
    okm &= (ass[2](X, Y) >= 0) == (dp <= 3 * bp)
    okm &= all((ass[3 + j](X, Y) >= 0) == (Dp <= 2 * Lp) for j in range(4))
    for t in WIT:
        DE, DF, D = gates(w, u, x, z, a, d, b, *t)
        mg = verify_761.tests(X, Y, *t)
        okm &= tuple(mg) == (w * D - DE, w * D + DE, u * D - DF, u * D + DF)
        okm &= (min(mg) > 0) == vhit(w, u, x, z, a, d, b, *t)
check(okm, 'assumptions equal I1, I2, I4*b, I3*Y_j and margins equal wD-+DE, uD-+DF at 500 random ordered rooms')

import z3
def solve(drop_ass=(), drop_wit=False, extra=None):
    s = z3.Solver()
    P = [[z3.Real(f'p{i}{j}') for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4): s.add(P[i][j] > 0)
    lin = lambda p: z3.Sum([C * P[r][c] for r, row in enumerate(coeffs(p)) for c, C in enumerate(row) if C])
    ops = ['>', '>', '>='] + ['>='] * 4
    for idx, (op, p) in enumerate(zip(ops, ass)):
        if idx in drop_ass: continue
        s.add(lin(p) > 0 if op == '>' else lin(p) >= 0)
    if not drop_wit:
        for t in WIT:
            s.add(z3.Or([lin(lambda X, Y, t=t, m=m: verify_761.tests(X, Y, *t)[m]) <= 0 for m in range(4)]))
    if extra: extra(s, P)
    return s.check()
fz = z3.Solver(); fz.from_file(str(D238 / 'mask761.smt2'))
check(str(fz.check()) == 'unsat', 'z3 on mask761.smt2: unsat')
check(str(solve()) == 'unsat', 'my independent z3 rebuild from the polynomials: unsat')
check(str(solve(drop_wit=True)) == 'sat', 'assumptions alone are satisfiable (not vacuous)')
for idx, nm in enumerate(['I1', 'I2*u', 'I4*b', 'I3*a', 'I3*d', 'I3*b', 'I3*(h-b)']):
    log(f'   drop {nm}: {solve(drop_ass=(idx,))}')
log(f'   drop all four I3 products: {solve(drop_ass=(3,4,5,6))}')

import cvc5
sv = cvc5.Solver(); ip = cvc5.InputParser(sv)
ip.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, text, 'm'); out = ''
while not ip.done():
    cmd = ip.nextCommand()
    if cmd.isNull(): break
    r = cmd.invoke(sv, ip.getSymbolManager()).strip()
    if r: out = r
check(out == 'unsat', f'cvc5 {cvc5.__version__ if hasattr(cvc5, "__version__") else ""} on generated text: unsat')

log(f'\nSUMMARY: {len(FAIL)} FAIL; CPU {time.process_time() - T0:.1f}s')
for m in FAIL: log('  FAIL:', m)
