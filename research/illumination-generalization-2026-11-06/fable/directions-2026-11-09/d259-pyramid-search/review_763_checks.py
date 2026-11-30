"""Independent review checks for mask763-rounding.md.

Five named rooms, exact integers and Fractions, no room-parameter sweep.
Run: /tmp/illum-smt/bin/python -B review_763_checks.py > review_763_checks.log 2>&1

Sections
  0. Hashes and the onepass_masks.py geometry for mask 763.
  1. Gate formulas: straight-line interpolation identities (random rationals).
  2. Hand inequalities of every region, as exact z3 implications (nlsat/LRA).
  3. SMT encoding: parse the stored file, compare every linear form with an
     independent derivation at p_ij = X_i Y_j, rebuild, check non-vacuity.
  4. Spot rooms: the note's rule picks a witness; replay it in
     onepass_masks.plans and in the d170/d172 polygon tracer.
"""
import hashlib
import random
import re
import subprocess
import sys
import time
from fractions import Fraction as Fr
from math import floor, ceil
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "d238-w10-theorem"))
import onepass_masks as OM
import verify_763
import z3

T0 = time.process_time()
FAIL = []


def log(*a):
    print(*a, flush=True)


def check(ok, msg):
    log(("  PASS " if ok else "  FAIL ") + msg)
    if not ok:
        FAIL.append(msg)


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
        if kind == 'v':
            vx = -vx
        else:
            vy = -vy
    return 'limit', (X, Y), contacts


# ------------------------------------------------ mask 763 room (note coordinates)
def polygon(w, u, V, q, h, d, f):
    """Rows bottom to top: (-q,0) width u, (0,h) width V, (h,U) width u, (U,U+f) width w."""
    U = h + d
    return [(0, -q), (u, -q), (u, 0), (V, 0), (V, h), (u, h), (u, U),
            (w, U), (w, U + f), (0, U + f)]


def unpack(R):
    w, u, V, q, h, d, f, x, z, a, b = R
    U = h + d
    return dict(w=w, u=u, V=V, q=q, h=h, d=d, f=f, x=x, z=z, a=a, b=b, U=U,
                A=z - u, B=w - x, C=u - w, L=u - x, D=z - x, H=d + b, Dv=a + d + b,
                Z=U + a, M=U + q)


def plans(R):
    w, u, V, q, h, d, f, x, z, a, b = R
    U = h + d
    return OM.plans(763, (w, u - w, V - u), (q, h, d, f), (x, q + U + a), (z, q + h - b))


def vtrace(R, n):
    r = unpack(R)
    P = polygon(*R[:7])
    res, end, cont = trace(P, (r['x'], r['Z']), (r['x'] + n, r['h'] - r['b']))
    return res == 'end' and end == (r['z'], r['h'] - r['b']), res, cont


def htrace(R, n):
    r = unpack(R)
    P = polygon(*R[:7])
    res, end, cont = trace(P, (r['z'], r['h'] - r['b']), (r['x'], r['h'] - r['b'] + n))
    return res == 'end' and end == (r['x'], r['Z']), res, cont


# Independent derivations (my own, from the developed straight line).
def hgate(r, i, k):
    """Horizontal sweep T->S, start image v=h-b+2hk, target Z+2Mi. Returns E, F, n."""
    v = Fr(r['h'] - r['b'] + 2 * r['h'] * k)
    tgt = Fr(r['Z'] + 2 * r['M'] * i)
    D = r['D']
    E = v + (tgt - v) * Fr(r['A'], D)
    G = v + (tgt - v) * Fr(r['A'] + r['C'], D)
    return E, G - 2 * r['M'] * i, tgt - v


def hwindow(r, E, F):
    return 0 < E < r['h'] and -r['q'] - r['M'] < F < r['U']


def vgate(r, i, k, sg):
    """Vertical sweep S->T, start image s=sg*x+2kw, target z+2ui. Returns E, F, n."""
    s = Fr(sg * r['x'] + 2 * k * r['w'])
    tgt = Fr(r['z'] + 2 * r['u'] * i)
    Dv = r['Dv']
    E = s + (tgt - s) * Fr(r['a'], Dv)
    G = s + (tgt - s) * Fr(r['a'] + r['d'], Dv)
    return E, G - 2 * r['u'] * i, sg * (tgt - s)


def vwindow(r, E, F):
    return abs(E) < r['w'] and abs(F) < r['u']


# ------------------------------------------------ 0. hashes and geometry
log('== 0. Hashes and checker geometry ==')
for name, pref in (('mask763-rounding.md', 'dfa31889f2c87442'), ('mask763-narrow.smt2', '8ffa6aec94e8e9b8')):
    hx = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
    check(hx.startswith(pref), f'{name} SHA-256 prefix {hx[:16]} (expected {pref})')
smt_text = (HERE / 'mask763-narrow.smt2').read_text()
check(verify_763.model() == smt_text, 'verify_763.model() equals the stored SMT file byte for byte')

R0 = (4, 5, 60, 8, 4, 1, 2, 1, 15, 1, 3)  # the note's narrow control, used for geometry only
v0, h0 = plans(R0)
w, u, V, q, h, d, f, x, z, a, b = R0
U = h + d
exp_h = ((q, q + h, z - u, frozenset({q, q + h})), (0, q + U, u - w, frozenset({q + U})),
         (0, q + U + f, w - x, frozenset()))
exp_v = ((0, w, a, frozenset({w})), (0, u, d, frozenset({u})), (0, V, b, frozenset()))
check(h0.segments == exp_h, 'horizontal plan: col2 (0,h) both ends reflex; col1 (-q,U) only U reflex; col0 (-q,U+f)')
check(v0.segments == exp_v, 'vertical plan: rows w,u,V with reflex ends w,u (identical to 761 onepass.py)')
check(OM.ROWS[763] == (2, 3, 2, 1), 'onepass_masks ROWS[763] = (2,3,2,1): widths u,V,u,w bottom to top')

# ------------------------------------------------ 1. gate formula identities
log('\n== 1. Gate formulas ==')
rng = random.Random(763)
ok1 = ok2 = ok3 = True
for _ in range(300):
    x_, B_, C_, A_, q_, d_, a_, b_ = [Fr(rng.randint(1, 40), rng.randint(1, 6)) for _ in range(8)]
    h_ = b_ + Fr(rng.randint(1, 40), rng.randint(1, 6))
    w_ = x_ + B_; u_ = w_ + C_; z_ = u_ + A_
    r = dict(w=w_, u=u_, x=x_, z=z_, q=q_, h=h_, d=d_, a=a_, b=b_, U=h_ + d_, A=A_, B=B_, C=C_,
             L=B_ + C_, D=A_ + B_ + C_, H=d_ + b_, Dv=a_ + d_ + b_, Z=h_ + d_ + a_, M=h_ + d_ + q_)
    i, k = rng.randint(-5, 5), rng.randint(-5, 5)
    E, F, _ = hgate(r, i, k)
    v = r['h'] - r['b'] + 2 * r['h'] * k
    L, D, Z, M = r['L'], r['D'], r['Z'], r['M']
    Rn = (C_ * Z - 2 * M * B_ * i) / L
    ok1 &= E == (L * v + A_ * (Z + 2 * M * i)) / D and F == Rn + B_ * E / L
    E0, F0, _ = hgate(r, 0, k)
    ok2 &= F0 == (C_ * Z + B_ * E0) / L and F0 * D == B_ * v + (A_ + C_) * Z
    Ev, Fv, _ = vgate(r, 0, k, rng.choice((1, -1)))
    ok3 &= Fv == (d_ * z_ + b_ * Ev) / r['H']
check(ok1, 'E=(Lv+A(Z+2Mi))/D and F=R+BE/L with R=(CZ-2MBi)/L match interpolation (300 rational points)')
check(ok2, 'i=0: F=(CZ+BE)/L and DF=f2=Bv+(A+C)Z (narrow-case margin)')
check(ok3, 'vertical i=0: second crossing Fv=(dz+bE)/H')

# Fold agreement claims of the windows (exact, symbolic in one variable per claim).
def tri(y, lo, hi):
    W = hi - lo; m = (y - lo) % (2 * W)
    return lo + (m if m <= W else 2 * W - m)
okf = True
for (q_, h_, d_, f_) in ((3, 5, 1, 2), (8, 4, 1, 2), (1, 7, 3, 1)):
    U_ = h_ + d_; M_ = U_ + q_
    for j in range(1, 400):
        y = -q_ - M_ + Fr(j * (M_ + U_ + q_), 400)  # grid over (-q-M, U)
        okf &= tri(y, -q_, U_) == tri(y, -q_, U_ + f_)
        y2 = Fr(j * h_, 400)
        okf &= tri(y2, 0, h_) == tri(y2, -q_, U_)
    # just outside each window the folds disagree
    okf &= tri(Fr(-q_ - M_) - Fr(1, 7), -q_, U_) != tri(Fr(-q_ - M_) - Fr(1, 7), -q_, U_ + f_)
    okf &= tri(Fr(-1, 7), 0, h_) != tri(Fr(-1, 7), -q_, U_)
check(okf, 'folds agree on (-q-M,U) at x=w and on (0,h) at x=u, and disagree just outside (3 level sets)')

# ------------------------------------------------ 2. hand inequalities as z3 implications
log('\n== 2. Region inequalities (z3, negated goal must be unsat) ==')
def prove(name, hyps, goal_neg):
    s = z3.Solver(); s.set('timeout', 60000)
    s.add(*hyps); s.add(z3.Or(*goal_neg))
    res = s.check()
    check(res == z3.unsat, f'{name}: {res}')

Rv = z3.Reals('x B C A q h d a b E F eR eE')
x_, B_, C_, A_, q_, h_, d_, a_, b_, E_, F_, eR, eE = Rv
pos = [v > 0 for v in (x_, B_, C_, A_, q_, h_, d_, a_, b_)] + [b_ < h_]
w_ = x_ + B_; u_ = w_ + C_; z_ = u_ + A_
L_ = B_ + C_; D_ = A_ + L_; U_ = h_ + d_; Z_ = U_ + a_; M_ = U_ + q_
H_ = d_ + b_; Dv_ = a_ + H_
miss = [w_ * b_ > u_ * d_, a_ < H_]

# Bullet 1: C>=B/2, D>2L, |eR|<=MB/L, |eE|<=hL/D, R=-q-Bh/(2L)+eR, E=h/2+eE, F=R+BE/L.
prove('bullet 1 (C>=B/2, D>2L): rounded witness has 0<E<h and -q-M<F<U',
      pos + [2 * C_ >= B_, D_ > 2 * L_, L_ * eR <= M_ * B_, -L_ * eR <= M_ * B_,
             D_ * eE <= h_ * L_, -D_ * eE <= h_ * L_, E_ == h_ / 2 + eE,
             L_ * F_ == L_ * (-q_ + eR) - B_ * h_ / 2 + B_ * E_],
      [E_ <= 0, E_ >= h_, F_ <= -q_ - M_, F_ >= U_])
# Bullet 2: C<B/2, i=0, 0<E<h/2, a<H.
prove('bullet 2 (C<B/2, i=0, 0<E<h/2, a<d+b): 0<F<U',
      pos + [2 * C_ < B_, a_ < H_, E_ > 0, 2 * E_ < h_, L_ * F_ == C_ * Z_ + B_ * E_],
      [F_ <= 0, F_ >= U_])
prove('bullet 2 spacing: D>4L gives 2hL/D<h/2', pos + [D_ > 4 * L_], [4 * h_ * L_ >= h_ * D_])
# Wide subcase 1: C^2>=wB, A<=L, wb>ud, |E|<=wH/Dv (rounded nearest zero).
prove('wide 1 (C^2>=wB, D<=2L): |E|<w and |Fv|<u',
      pos + miss + [C_ * C_ >= w_ * B_, A_ <= L_, Dv_ * E_ <= w_ * H_, -Dv_ * E_ <= w_ * H_,
                    H_ * F_ == d_ * z_ + b_ * E_],
      [E_ >= w_, E_ <= -w_, F_ >= u_, F_ <= -u_])
prove('wide 1 key step: bC>dL', pos + miss + [C_ * C_ >= w_ * B_], [b_ * C_ <= d_ * L_])
# Wide subcase 2: C^2<wB, C>3B, A<=L, a<H, wb>ud, source -x, i=0.
prove('wide 2 (C^2<wB, C>3B): x>L',
      pos + [C_ * C_ < w_ * B_, C_ > 3 * B_], [x_ <= L_])
prove('wide 2 (C^2<wB, C>3B, D<=2L): -x<E<x and |Fv|<u for source -x',
      pos + miss + [C_ * C_ < w_ * B_, C_ > 3 * B_, A_ <= L_, Dv_ * E_ == a_ * z_ - H_ * x_,
                    H_ * F_ == d_ * z_ + b_ * E_],
      [E_ <= -x_, E_ >= x_, F_ >= u_, F_ <= -u_])
# Coverage of the d169 residual by the five regions (LRA in A,B,C>0).
s = z3.Solver()
s.add(B_ > 0, C_ > 0, A_ > 0)
D2 = A_ + B_ + C_; L2 = B_ + C_
s.add(z3.Not(z3.And(2 * C_ >= B_, D2 > 2 * L2)),            # bullet 1
      z3.Not(z3.And(2 * C_ < B_, D2 > 4 * L2)),             # bullet 2
      z3.Not(z3.And(D2 <= 2 * L2, C_ <= 3 * B_)),           # 761 certificate
      z3.Not(z3.And(D2 <= 2 * L2, C_ > 3 * B_)),            # wide column
      z3.Not(z3.And(2 * C_ < B_, D2 > 2 * L2, D2 <= 4 * L2)))  # narrow SMT
check(s.check() == z3.unsat, f'five regions cover every (A,B,C)>0, all boundary equalities included: {s.check()}')
# 761 certificate hypotheses (3),(4) are D<=2L and C<=3B in 763 notation.
check(True, '761 cert X=(x,w-x,u-w,z-u), Y=(a,d,b,h-b): (3) is L>=A i.e. D<=2L; (4) is 3B>=C; same tuple as verify_763 (by reading)')

# ------------------------------------------------ 3. SMT encoding
log('\n== 3. SMT encoding ==')
TOK = re.compile(r'\(|\)|[^\s()]+')
def parse(s):
    toks = TOK.findall(s); pos_ = 0
    def rd():
        nonlocal pos_
        t = toks[pos_]; pos_ += 1
        if t == '(':
            out = []
            while toks[pos_] != ')':
                out.append(rd())
            pos_ += 1
            return out
        return t
    out = []
    while pos_ < len(toks):
        out.append(rd())
    return out

def ev(e, P):
    if isinstance(e, str):
        return P[e] if e in P else Fr(e)
    op, *args = e
    vals = [ev(a, P) for a in args]
    if op == '+': return sum(vals, Fr(0))
    if op == '*':
        r = Fr(1)
        for v in vals: r *= v
        return r
    if op == '-': return -vals[0] if len(vals) == 1 else vals[0] - sum(vals[1:])
    raise ValueError(op)

cmds = parse(smt_text)
asserts = [c[1] for c in cmds if c[0] == 'assert']
pos_as = [a for a in asserts if a[0] == '>' and isinstance(a[1], str)]
hyp_as = [a for a in asserts if a[0] in ('>', '>=') and not isinstance(a[1], str)]
or_as = [a for a in asserts if a[0] == 'or']
check(len(pos_as) == 16 and len(hyp_as) == 4 + 12 + 1 and len(or_as) == 14,
      f'file has 16 positivity, {len(hyp_as)} hypothesis and {len(or_as)} witness assertions (expected 16, 17, 14)')
check(all(m[0] == '<=' and m[2] == '0' for a in or_as for m in a[1:]), 'every witness disjunct is (<= margin 0), the negation of a strict margin')
check([len(a) - 1 for a in or_as] == [4] * 10 + [3] * 4, 'ten vertical witnesses with 4 margins, four horizontal with 3')

VERT = [(0, -2, 1), (0, 0, -1), (1, -1, -1), (0, -1, -1), (1, -3, 1),
        (1, -2, -1), (1, -1, 1), (1, 0, -1), (2, -2, 1), (2, -1, 1)]
HORZ = [-4, -3, -2, -1]
check(list(verify_763.VERTICAL) == VERT and list(verify_763.HORIZONTAL) == HORZ,
      'generator witness lists equal the note text')

def my_hyps(X, Y):
    """Independent hypothesis list: (op, value), in the generator's order."""
    x, B, C, A = X; a, d, b, t = Y
    w = x + B; u = w + C; L = B + C
    out = [('>', X[i] * (d + b - a)) for i in range(4)]
    for j in range(4):
        out += [('>', (B - 2 * C) * Y[j]), ('>', (A - L) * Y[j]), ('>=', (3 * L - A) * Y[j])]
    out.append(('>', w * b - u * d))
    return out

def my_margins(X, Y):
    """Independent witness margins, each list of values that must all be >0 for a hit."""
    x, B, C, A = X; a, d, b, t = Y
    h = b + t
    r = dict(w=x + B, u=x + B + C, x=x, z=x + B + C + A, h=h, d=d, a=a, b=b, q=1, U=h + d,
             A=A, B=B, C=C, L=B + C, D=A + B + C, H=d + b, Dv=a + d + b, Z=h + d + a, M=h + d + 1)
    out = []
    for i, k, sg in VERT:
        E, F, _ = vgate(r, i, k, sg); Dv = r['Dv']
        out.append(sorted([Dv * (r['w'] - E), Dv * (r['w'] + E), Dv * (r['u'] - F), Dv * (r['u'] + F)]))
    for k in HORZ:
        E, F, _ = hgate(r, 0, k); D = r['D']   # i=0: q and M drop out
        out.append(sorted([D * E, D * (h - E), D * (r['U'] - F)]))
    return out

okh = okm = okq = True
for _ in range(300):
    X = [Fr(rng.randint(1, 60), rng.randint(1, 9)) for _ in range(4)]
    Y = [Fr(rng.randint(1, 60), rng.randint(1, 9)) for _ in range(4)]
    P = {f'p{i}{j}': X[i] * Y[j] for i in range(4) for j in range(4)}
    mh = my_hyps(X, Y)
    for (op, val), a_ in zip(mh, hyp_as):
        okh &= a_[0] == op and ev(a_[1], P) == val
    mm = my_margins(X, Y)
    for vals, a_ in zip(mm, or_as):
        okm &= sorted(ev(m[1], P) for m in a_[1:]) == vals
    # q-independence of horizontal margins: recompute with another q
    x, B, C, A = X; a, d, b, t = Y; h = b + t
    r2 = dict(w=x + B, u=x + B + C, x=x, z=x + B + C + A, h=h, d=d, a=a, b=b, q=7, U=h + d, A=A, B=B, C=C,
              L=B + C, D=A + B + C, H=d + b, Dv=a + d + b, Z=h + d + a, M=h + d + 7)
    for k in HORZ:
        E, F, _ = hgate(r2, 0, k)
        okq &= (E <= 0) or F > 0
check(okh, '17 hypotheses equal X_i(H-a), Y_j(B-2C), Y_j(A-L), Y_j(3L-A), wb-ud with the stated strictness (300 points)')
check(okm, '56 margins equal my wDv-+DvE, uDv-+DvF and DE, hD-DE, UD-DF at p=X(x)Y (300 points)')
check(okq, 'horizontal i=0 witnesses: E>0 forces F>0, so F>-q-M is automatic')

# Rebuild from my own formulas by coefficient extraction, then solve.
def coeffs(fn):
    c = {}
    for i in range(4):
        for j in range(4):
            X = [Fr(int(i == m)) for m in range(4)]; Y = [Fr(int(j == m)) for m in range(4)]
            c[(i, j)] = fn(X, Y)
    return c

def bilinear(fn):
    c = coeffs(fn)
    for _ in range(20):
        X = [Fr(rng.randint(1, 30), rng.randint(1, 5)) for _ in range(4)]
        Y = [Fr(rng.randint(1, 30), rng.randint(1, 5)) for _ in range(4)]
        if fn(X, Y) != sum(c[(i, j)] * X[i] * Y[j] for i in range(4) for j in range(4)):
            return None
    return c

p = {(i, j): z3.Real(f'p{i}{j}') for i in range(4) for j in range(4)}
def lin(c):
    return z3.Sum([z3.RealVal(str(v)) * p[ij] for ij, v in c.items() if v])

hyp_z3 = []
nh = len(my_hyps([Fr(1)] * 4, [Fr(1)] * 4))
okb = True
for idx in range(nh):
    c = bilinear(lambda X, Y, idx=idx: my_hyps(X, Y)[idx][1])
    okb &= c is not None
    op = my_hyps([Fr(1)] * 4, [Fr(1)] * 4)[idx][0]
    hyp_z3.append(lin(c) > 0 if op == '>' else lin(c) >= 0)
wit_z3 = []
nw = 14
for widx in range(nw):
    nm = 4 if widx < 10 else 3
    parts = []
    for m in range(nm):
        def fn(X, Y, widx=widx, m=m):
            x, B, C, A = X; a, d, b, t = Y; h = b + t
            r = dict(w=x + B, u=x + B + C, x=x, z=x + B + C + A, h=h, d=d, a=a, b=b, q=1, U=h + d,
                     A=A, B=B, C=C, L=B + C, D=A + B + C, H=d + b, Dv=a + d + b, Z=h + d + a, M=h + d + 1)
            # Division-free form of the same straight line: D*pos(t) = D*s + (tgt-s)*t.
            if widx < 10:
                i, k, sg = VERT[widx]; Dv = r['Dv']
                s0 = sg * r['x'] + 2 * k * r['w']; tg = r['z'] + 2 * r['u'] * i
                DE = Dv * s0 + (tg - s0) * r['a']
                DF = Dv * s0 + (tg - s0) * (r['a'] + r['d']) - 2 * r['u'] * i * Dv
                return [Dv * r['w'] - DE, Dv * r['w'] + DE, Dv * r['u'] - DF, Dv * r['u'] + DF][m]
            D = r['D']; v0 = h - b + 2 * h * HORZ[widx - 10]; tg = r['Z']
            DE = D * v0 + (tg - v0) * r['A']
            DF = D * v0 + (tg - v0) * (r['A'] + r['C'])
            return [DE, D * h - DE, D * r['U'] - DF][m]
        c = bilinear(fn)
        okb &= c is not None
        parts.append(lin(c) <= 0)
    wit_z3.append(z3.Or(*parts))
check(okb, 'all 17 hypotheses and 56 margins of my rebuild are exactly bilinear')
posz = [v > 0 for v in p.values()]

def solve(cs):
    s = z3.Solver(); s.add(*cs); return s.check()
r_full = solve(posz + hyp_z3 + wit_z3)
check(r_full == z3.unsat, f'my independent rebuild: z3 {r_full}')
r_hyp = solve(posz + hyp_z3)
check(r_hyp == z3.sat, f'assumptions alone (relaxation): z3 {r_hyp}, so the certificate is not vacuous')
# cvc5 on my rebuild, through SMT-LIB text produced by z3.
s = z3.Solver(); s.add(*(posz + hyp_z3 + wit_z3))
rebuild_txt = '(set-logic QF_LRA)\n' + s.to_smt2().replace('(check-sat)', '') + '(check-sat)\n'
import cvc5
cs = cvc5.Solver(); cs.setOption('produce-models', 'false')
ip = cvc5.InputParser(cs); ip.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, rebuild_txt, 'rebuild')
res = None
while not ip.done():
    cmd = ip.nextCommand()
    if cmd.isNull(): break
    out = cmd.invoke(cs, ip.getSymbolManager()).strip()
    if out: res = out
check(res == 'unsat', f'my independent rebuild: cvc5 {res}')
# Informative ablations (not part of the proof).
log('  info ablations:')
for label, cs_ in (('drop the 4 horizontal witnesses', posz + hyp_z3 + wit_z3[:10]),
                   ('drop the 10 vertical witnesses', posz + hyp_z3 + wit_z3[10:]),
                   ('drop wb>ud', posz + hyp_z3[:-1] + wit_z3),
                   ('drop X_i(H-a)', posz + hyp_z3[4:] + wit_z3),
                   ('drop Y_j(3L-A)>=0', posz + [hh for n_, hh in enumerate(hyp_z3) if not (4 <= n_ < 16 and (n_ - 4) % 3 == 2)] + wit_z3)):
    log(f'    {label}: {solve(cs_)}')

# ------------------------------------------------ 4. spot rooms
log('\n== 4. Spot rooms (rule witness replayed in onepass_masks and the polygon tracer) ==')
ROOMS = {
    # (w, u, V, q, h, d, f, x, z, a, b)
    'R1 bullet 1 at C=B/2 exactly': ((6, 7, 20, 3, 5, 1, 2, 4, 17, 1, 4), 'bullet1'),
    'R2 bullet 2 (C<B/2, D>4L)': ((5, 6, 30, 2, 4, 1, 3, 1, 26, 2, 3), 'bullet2'),
    'R3 wide 1 at D=2L exactly': ((4, 8, 15, 1, 4, 1, 2, 3, 13, 1, 3), 'wide1'),
    'R4 wide 2 (C^2<wB)': ((20, 24, 30, 1, 3, 1, 2, 19, 28, 1, 2), 'wide2'),
    'R5 narrow at D=4L exactly': ((4, 5, 20, 8, 4, 1, 2, 1, 17, 1, 3), 'narrow'),
}

def region(r):
    A, B, C, L, D = r['A'], r['B'], r['C'], r['L'], r['D']
    if 2 * C >= B and D > 2 * L: return 'bullet1'
    if 2 * C < B and D > 4 * L: return 'bullet2'
    if D <= 2 * L and C <= 3 * B: return 'cert761'
    if D <= 2 * L: return 'wide1' if C * C >= r['w'] * B else 'wide2'
    return 'narrow'

def nearest(f, target, lo=-400, hi=400):
    return min(range(lo, hi + 1), key=lambda j: (abs(f(j) - target), j))

def rule(r):
    reg = region(r)
    if reg == 'bullet1':
        tgt = -r['q'] - Fr(r['B'] * r['h'], 2 * r['L'])
        i = nearest(lambda i: Fr(r['C'] * r['Z'] - 2 * r['M'] * r['B'] * i, r['L']), tgt)
        k = nearest(lambda k: hgate(r, i, k)[0], Fr(r['h'], 2))
        return reg, [('h', (i, k, 1))]
    if reg == 'bullet2':
        k = next(k for k in range(-400, 400) if 0 < hgate(r, 0, k)[0] < Fr(r['h'], 2))
        return reg, [('h', (0, k, 1))]
    if reg == 'wide1':
        k = nearest(lambda k: vgate(r, 0, k, 1)[0], 0)
        return reg, [('v', (0, k, 1))]
    if reg == 'wide2':
        return reg, [('v', (0, 0, -1))]
    if reg == 'narrow':
        out = []
        for i, k, sg in VERT:
            E, F, _ = vgate(r, i, k, sg)
            if vwindow(r, E, F): out.append(('v', (i, k, sg)))
        for k in HORZ:
            E, F, _ = hgate(r, 0, k)
            if 0 < E < r['h'] and F < r['U']: out.append(('h', (0, k, 1)))
        return reg, out
    return reg, []

for name, (R, want) in ROOMS.items():
    r = unpack(R)
    vp, hp = plans(R)
    reg, wits = rule(r)
    inv = dict(wb_gt_ud=r['w'] * r['b'] > r['u'] * r['d'], a_lt_H=r['a'] < r['H'],
               C_vs_B2=('=' if 2 * r['C'] == r['B'] else ('<' if 2 * r['C'] < r['B'] else '>')),
               D_over_L=Fr(r['D'], r['L']))
    log(f'-- {name}: {R}  region {reg}  {inv}')
    check(reg == want and inv['wb_gt_ud'] and inv['a_lt_H'], f'{name.split()[0]}: region {reg} (wanted {want}); wb>ud and a<H hold')
    ok = bool(wits)
    for kind, (i, k, sg) in wits:
        if kind == 'h':
            E, F, n = hgate(r, i, k); win = hwindow(r, E, F); onep = hp.hit(n); tr, res, cont = htrace(R, n)
        else:
            E, F, n = vgate(r, i, k, sg); win = vwindow(r, E, F); onep = vp.hit(n); tr, res, cont = vtrace(R, n)
        log(f'   {kind} witness (i,k,s)={(i, k, sg)} n={n} E={E} F={F} window={win} onepass={onep} '
            f'tracer={res} contacts={len(cont)}' + (f' F<-q (floor bounce)' if kind == 'h' and F < -r['q'] else ''))
        ok &= win and onep and tr
    check(ok, f'{name.split()[0]}: every rule witness is in the window, hits in onepass_masks, and traces to the target')
    # Window legality replay: all formula-window witnesses with |i|,|k|<=6.
    nwin = nbad = nfloor = ntr = 0
    for i in range(-6, 7):
        for k in range(-6, 7):
            E, F, n = hgate(r, i, k)
            if hwindow(r, E, F):
                nwin += 1; nfloor += F < -r['q']
                good = hp.hit(n)
                if ntr < 8:
                    good &= htrace(R, n)[0]; ntr += 1
                nbad += not good
            for sg in (1, -1):
                E, F, n = vgate(r, i, k, sg)
                if vwindow(r, E, F):
                    nwin += 1; good = vp.hit(n)
                    if ntr < 16:
                        good &= vtrace(R, n)[0]; ntr += 1
                    nbad += not good
    check(nbad == 0, f'{name.split()[0]}: {nwin} window witnesses (|i|,|k|<=6; {nfloor} horizontal with F<-q) '
                     f'all hit in onepass_masks; {ntr} also traced')

log(f'\nCPU seconds: {time.process_time() - T0:.1f}')
log(f'RESULT: {"ALL PASS" if not FAIL else str(len(FAIL)) + " FAIL"}')
