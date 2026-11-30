"""Independent checks for mask6131-rounding.md and mask5111-rounding.md.

Run: /tmp/illum-smt/bin/python -B review_6131_5111_checks.py > review_6131_5111_checks.log

Sections
  A. Hashes of the reviewed notes and SMT inputs; generators reproduce the files.
  B. Polynomial identity: every stored SMT assumption and witness margin equals
     the value computed here from the notes' own formulas, at p_ij = X_i Y_j.
  C. Independent z3 rebuild from those formulas: unsat with all clauses, sat on
     assumptions alone, and sat when one analytic threshold is dropped.
  D. Nonlinear z3 check that the three 6131 certificate margins imply all three
     6131 windows (i=j=0).
  E. Five hand-picked rooms. For each, the notes' witnesses replay in
     onepass_masks.py and in an exact polygon tracer written here.
No parameter sweep over rooms. Random points in B are identity tests only.
"""
import random
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction as Fr
from math import floor, ceil
from pathlib import Path
import hashlib

import z3

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "d238-w10-theorem"))
import onepass_masks as OM
import verify_6131 as G6
import verify_5111 as G5

NPASS = NFAIL = 0


def check(ok, msg):
    global NPASS, NFAIL
    NPASS += bool(ok)
    NFAIL += not ok
    print(("PASS " if ok else "FAIL ") + msg, flush=True)


# ---------------------------------------------------------------- A. hashes
print("== A. Hashes and regeneration")
for name, prefix in (("mask6131-rounding.md", "342c83d596bb5b22"),
                     ("mask5111-rounding.md", "9f670fe229cafb79"),
                     ("mask6131-mid.smt2", "160981a8dc6d6c22"),
                     ("mask5111-remainder.smt2", "77cf2247bca3b57c")):
    h = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
    check(h.startswith(prefix), f"{name} sha256 {h[:16]}")
check(G6.model() + "\n" == (HERE / "mask6131-mid.smt2").read_text(), "verify_6131.py reproduces mask6131-mid.smt2")
check(G5.model() + "\n" == (HERE / "mask5111-remainder.smt2").read_text(), "verify_5111.py reproduces mask5111-remainder.smt2")


# ------------------------------------------- independent formulas from notes
def vert761(w, u, x, z, a, d, b, i, k, s):
    """761 vertical margins times D: wD-DE, wD+DE, uD-DF, uD+DF."""
    D = a + d + b
    src = s * x + 2 * k * w
    DE = (d + b) * src + a * (z + 2 * u * i)
    DF = b * src + (a + d) * z - 2 * b * u * i
    return (w * D - DE, w * D + DE, u * D - DF, u * D + DF)


def g6131(B, c, t, A, a, d, h, b, q, i, j, k, s):
    U, C = h + d, c + t
    L, l = B + C, B + t
    D, Z, M = A + L, U + a, q + U
    v = s * (h - b) + 2 * h * k
    E = Fr(L * v + A * (Z + 2 * U * i + 2 * M * j), D)
    R = Fr(c * (Z + 2 * M * j) - 2 * U * i * l, L)
    F = R + Fr(l, L) * E
    G = Fr(B, l) * F + Fr(t * Z, l) - 2 * M * Fr(B, l) * j
    return E, F, G


def win6131(E, F, G, h, U, M, q):
    return abs(E) < h and abs(F - U) < U and abs(G + q) < M


def g5111(B, C, t, A, a, d, h, b, q, i, j, k, s):
    U = h + d
    L, K = B + C, B + C + t
    D, Z, m, M = K + A, U + a, q + h, q + U
    v = s * (h - b) + 2 * h * k
    E = Fr(K * v + A * (Z + 2 * m * i + 2 * M * j), D)
    F = Fr(L, K) * E + Fr(t * (Z + 2 * M * j) - 2 * m * i * L, K)
    G = Fr(B, L) * F + Fr(C * Z - 2 * M * j * B, L)
    return E, F, G


def win5111(E, F, G, h, U, q):
    return 0 < E < 2 * h and -2 * q - h < F < h and -2 * q - U < G < U


# Margin lists as the notes state them, from named variables.
def asm6131(x, B, C, A, a, d, b, s):
    w, u = x + B, x + B + C
    out = [(">", Xi * (d + b - a)) for Xi in (x, B, C, A)]
    for Yj in (a, d, b, s):
        out += [(">", (B - C) * Yj), (">", (A - B - C) * Yj), (">=", (3 * (B + C) - A) * Yj)]
    out.append((">", w * b - u * d))
    return out


def wit6131(x, B, C, A, a, d, b, s):
    h = b + s
    w, u, z = x + B, x + B + C, x + B + C + A
    U, D = h + d, A + B + C
    out = []
    for i, src in G6.VERTICAL.items():
        for k, sg in src:
            out.append(vert761(w, u, x, z, a, d, b, i, k, sg))
    for k, sg in G6.HORIZONTAL:
        # At i=j=0 the margins depend on c,t only through C=c+t; split C as C/3+2C/3.
        E, F, G = g6131(B, C / 3, 2 * C / 3, A, a, d, h, b, 1, 0, 0, k, sg)
        out.append((D * E, h * D - D * E, U * D - D * G))
    return out


def asm5111(x, B, C, t, A, a, d, b, s, q):
    h = b + s
    w, u = x + B, x + B + C
    out = []
    for Xi in (x, B, C, t, A):
        out += [(">", Xi * (d + b - a)), (">", Xi * (6 * h - q))]
    for Yj in (a, d, b, s, q):
        out += [(">", (B - C) * Yj), (">", (t + A - B - C) * Yj), (">=", (3 * (B + C) - t - A) * Yj)]
    out += [(">", w * b - u * d), (">", a * C - d * B)]
    return out


def wit5111(x, B, C, t, A, a, d, b, s, q):
    h = b + s
    w, u, z = x + B, x + B + C, x + B + C + t + A
    U, D = h + d, B + C + t + A
    out = []
    for i, src in G5.VERTICAL.items():
        for k, sg in src:
            out.append(vert761(w, u, x, z, a, d, b, i, k, sg))
    for i, src in G5.HORIZONTAL.items():
        for k, sg in src:
            E, F, G = g5111(B, C, t, A, a, d, h, b, q, i, 0, k, sg)
            out.append((D * E, 2 * h * D - D * E, D * F + (2 * q + h) * D, h * D - D * F,
                        D * G + (2 * q + U) * D, U * D - D * G))
    return out


# ---------------------------------------------------------------- B. parse SMT
TERM = re.compile(r"\(\* (\(- \d+\)|\d+) p(\d)(\d)\)")


def parse_form(text):
    coef = {}
    for c, i, j in TERM.findall(text):
        c = -int(c[3:-1]) if c.startswith("(-") else int(c)
        coef[int(i), int(j)] = coef.get((int(i), int(j)), 0) + c
    return coef


def parse_smt(path):
    assumptions, clauses, positivity = [], [], 0
    for line in path.read_text().splitlines():
        if re.fullmatch(r"\(assert \(> p\d\d 0\)\)", line):
            positivity += 1
        elif line.startswith("(assert (or"):
            parts = line.split("(<= ")[1:]
            clauses.append([parse_form(p) for p in parts])
        elif line.startswith("(assert ("):
            op = ">=" if line.startswith("(assert (>=") else ">"
            assumptions.append((op, parse_form(line)))
    return positivity, assumptions, clauses


def ev(coef, X, Y):
    return sum(c * X[i] * Y[j] for (i, j), c in coef.items())


def identity_check(label, path, nx, ny, asm_fn, wit_fn, npts=60):
    rng = random.Random(20261129)
    pts = []
    for _ in range(npts):
        X = [Fr(rng.randint(1, 97), rng.randint(1, 13)) for _ in range(nx)]
        Y = [Fr(rng.randint(1, 97), rng.randint(1, 13)) for _ in range(ny)]
        pts.append((X, Y))
    positivity, A, W = parse_smt(path)
    check(positivity == nx * ny, f"{label}: {positivity} positive products")
    stored_a = Counter((op, tuple(ev(c, X, Y) for X, Y in pts)) for op, c in A)
    mine_a = Counter()
    rows = [asm_fn(*X, *Y) for X, Y in pts]
    for r in range(len(rows[0])):
        mine_a[(rows[0][r][0], tuple(row[r][1] for row in rows))] += 1
    check(stored_a == mine_a, f"{label}: {len(A)} assumptions equal the note's inequalities as bilinear forms")
    stored_w = Counter(tuple(sorted(tuple(ev(c, X, Y) for X, Y in pts) for c in cl)) for cl in W)
    wrows = [wit_fn(*X, *Y) for X, Y in pts]
    mine_w = Counter()
    for r in range(len(wrows[0])):
        cols = [tuple(wrows[p][r][m] for p in range(npts)) for m in range(len(wrows[0][r]))]
        mine_w[tuple(sorted(cols))] += 1
    check(stored_w == mine_w, f"{label}: {len(W)} witness clauses equal the note's margins (each '<= 0')")
    return A, W


print("\n== B. Stored SMT text equals the notes' formulas")
identity_check("6131", HERE / "mask6131-mid.smt2", 4, 4, asm6131, wit6131)
identity_check("5111", HERE / "mask5111-remainder.smt2", 5, 5, asm5111, wit5111)


# ---------------------------------------------- C. independent z3 rebuild
def coeffs(fn, nx, ny):
    """Bilinear coefficients by a mixed second difference at the all-ones point.

    B showed each form is exactly bilinear, so f(X,Y)=X^T C Y and
    C_ij = f(1+e_i,1+e_j) - f(1+e_i,1) - f(1,1+e_j) + f(1,1). All denominators
    of the note's formulas stay positive at these points."""
    one = lambda n, r=None: [Fr(1 + (k == r)) for k in range(n)]
    f00 = fn(one(nx), one(ny))
    fi = [fn(one(nx, i), one(ny)) for i in range(nx)]
    fj = [fn(one(nx), one(ny, j)) for j in range(ny)]
    return [fn(one(nx, i), one(ny, j)) - fi[i] - fj[j] + f00 for i in range(nx) for j in range(ny)]


def build(nx, ny, asm_fn, wit_fn, drop=()):
    p = [[z3.Real(f"q{i}{j}") for j in range(ny)] for i in range(nx)]
    s = z3.Solver()
    for row in p:
        for v in row:
            s.add(v > 0)
    flat = [p[i][j] for i in range(nx) for j in range(ny)]

    def lin(vals):
        return z3.Sum([z3.RealVal(c) * v for c, v in zip(vals, flat) if c])

    na = len(asm_fn(*([Fr(1)] * (nx + ny))))
    for r in range(na):
        if r in drop:
            continue
        op = asm_fn(*([Fr(1)] * (nx + ny)))[r][0]
        vals = coeffs(lambda X, Y: asm_fn(*X, *Y)[r][1], nx, ny)
        s.add(lin(vals) > 0 if op == ">" else lin(vals) >= 0)
    base = s.assertions()
    nw = len(wit_fn(*([Fr(1)] * (nx + ny))))
    clauses = []
    for r in range(nw):
        nm = len(wit_fn(*([Fr(1)] * (nx + ny)))[r])
        clauses.append(z3.Or([lin(coeffs(lambda X, Y: wit_fn(*X, *Y)[r][m], nx, ny)) <= 0
                              for m in range(nm)]))
    return s, clauses


print("\n== C. Independent z3 rebuild from the notes' formulas")
for label, nx, ny, af, wf, drops in (
    ("6131", 4, 4, asm6131, wit6131, {"A<=3L (D<=4L)": [6, 9, 12, 15]}),
    ("5111", 5, 5, asm5111, wit5111, {"q<6h": [1, 3, 5, 7, 9], "D<=4L": [12, 15, 18, 21, 24]}),
):
    s, cl = build(nx, ny, af, wf)
    check(s.check() == z3.sat, f"{label}: assumptions alone are satisfiable")
    s.push(); s.add(cl); r = s.check(); s.pop()
    check(r == z3.unsat, f"{label}: rebuilt certificate is {r}")
    for name, idx in drops.items():
        s2, cl2 = build(nx, ny, af, wf, drop=set(idx))
        s2.add(cl2)
        r2 = s2.check()
        print(f"   {label}: dropping {name} gives {r2} (sensitivity, not a pass condition)")

# Index sanity for drops: print the dropped forms.
print("   6131 assumption 6 is", "(3(B+C)-A)a >= 0" if asm6131(*([Fr(1)] * 8))[6][0] == ">=" else "?")
print("   5111 assumption 12 is", ">=" if asm5111(*([Fr(1)] * 10))[12][0] == ">=" else "?",
      "; assumption 1 is X0(6h-q)")


# ---------------------------------------------- D. 6131 margins imply windows
print("\n== D. 6131: certificate margins imply all three windows (nonlinear z3)")
B, C, A, a, d, b, h, q, Ev = z3.Reals("B C A a d b h q E")
cc, tt = z3.Reals("c t")
s = z3.Solver()
s.add(*(v > 0 for v in (B, cc, tt, A, a, d, b, q)), h > b)
U, Cs, L, l = h + d, cc + tt, B + cc + tt, B + tt
Z, M = U + a, q + U
# i=j=0: F=(lE+cZ)/L, G=(BF+tZ)/l
s.add(Ev > 0, Ev < h)
Fv = (l * Ev + cc * Z) / L
Gv = (B * Fv + tt * Z) / l
s.add(Gv < U)
s.add(z3.Not(z3.And(Fv > 0, Fv < 2 * U, Gv > -2 * q - U)))
check(s.check() == z3.unsat, "0<E<h and G<U imply |F-U|<U and |G+q|<M for every c,t,q>0")


# ---------------------------------------------- E. polygon tracer and rooms
def polygon(mask, gx, gy):
    X = [0]
    for g in gx:
        X.append(X[-1] + g)
    Y = [0]
    for g in gy:
        Y.append(Y[-1] + g)
    widths = [X[r] for r in OM.ROWS[mask]]
    pts = [(0, Y[0])]
    for r, wd in enumerate(widths):
        pts += [(wd, Y[r]), (wd, Y[r + 1])]
    pts.append((0, Y[-1]))
    clean = []
    for p in pts:
        if not clean or clean[-1] != p:
            clean.append(p)
    return clean


def trace(poly, P, d, target, max_bounce=20000):
    """Exact billiard trace. Returns ('hit'|'corner'|'limit', contacts)."""
    px, py = Fr(P[0]), Fr(P[1])
    dx, dy = Fr(d[0]), Fr(d[1])
    edges = list(zip(poly, poly[1:] + poly[:1]))
    verts = set(poly)
    contacts = []
    tx, ty = Fr(target[0]), Fr(target[1])
    for _ in range(max_bounce):
        best = None
        for (x1, y1), (x2, y2) in edges:
            if x1 == x2 and dx != 0:
                t = (x1 - px) / dx
                yy = py + t * dy
                if t > 0 and min(y1, y2) <= yy <= max(y1, y2):
                    if best is None or t < best[0]:
                        best = (t, "v")
            elif y1 == y2 and dy != 0:
                t = (y1 - py) / dy
                xx = px + t * dx
                if t > 0 and min(x1, x2) <= xx <= max(x1, x2):
                    if best is None or t < best[0]:
                        best = (t, "h")
        t, kind = best
        # Target on the open segment before the wall?
        if dx != 0:
            tt_ = (tx - px) / dx
        else:
            tt_ = (ty - py) / dy if px == tx else None
        if tt_ is not None and 0 < tt_ < t and py + tt_ * dy == ty and px + tt_ * dx == tx:
            return "hit", contacts
        qx, qy = px + t * dx, py + t * dy
        if (qx, qy) in verts:
            return "corner", contacts + [(qx, qy)]
        contacts.append((qx, qy))
        if kind == "v":
            dx = -dx
        else:
            dy = -dy
        px, py = qx, qy
    return "limit", contacts


def fmt(p):
    return "(" + ",".join(str(v) for v in p) + ")"


def room6131(w, e, u, V, q, h, d, f, x, z, a, b):
    gx, gy = (w, e - w, u - e, V - u), (q, h, d, f)
    U = h + d
    S, T = (x, q + U + a), (z, q + h - b)
    return gx, gy, S, T


def room5111(w, u, e, V, q, h, d, f, x, z, a, b):
    gx, gy = (w, u - w, e - u, V - e), (q, h, d, f)
    U = h + d
    S, T = (x, q + U + a), (z, q + h - b)
    return gx, gy, S, T


def replay(mask, gx, gy, S, T, kind, n, label, show=True):
    v, hplan = OM.plans(mask, gx, gy, S, T)
    poly = polygon(mask, gx, gy)
    if kind == "v":
        ok1 = v.hit(n)
        res, cont = trace(poly, S, (n, -v.distance), T)
    else:
        ok1 = hplan.hit(n)
        res, cont = trace(poly, T, (-hplan.distance, n), S)
    check(ok1 and res == "hit",
          f"{label}: {kind} numerator {n}: onepass {ok1}, tracer {res}, {len(cont)} contacts")
    return cont


def vertical_witness_numerators(w, u, x, z, a, d, b, wit):
    out = []
    for i, src in wit.items():
        for k, sg in src:
            m = vert761(w, u, x, z, a, d, b, i, k, sg)
            if all(v > 0 for v in m):
                out.append((i, k, sg, sg * (z + 2 * u * i - (sg * x + 2 * k * w))))
    return out


print("\n== E. Rooms (5 total), witnesses replayed in onepass_masks.py and the tracer")

# Structural: vertical sweeps of both masks equal the 761 rows w,u,V.
for mask, (gx, gy, S, T), (w, u, V) in (
    (6131, room6131(8, 10, 13, 40, 2, 5, 1, 6, 1, 35, 4, 4), (8, 13, 40)),
    (5111, room5111(8, 13, 20, 40, 2, 5, 1, 6, 1, 35, 4, 4), (8, 13, 40)),
):
    v, _ = OM.plans(mask, gx, gy, S, T)
    widths = [(hi - lo, sing) for lo, hi, _, sing in v.segments]
    check(widths == [(w, {w}), (u, {u}), (V, set())] and all(lo == 0 for lo, *_ in v.segments),
          f"{mask}: vertical sweep visits widths w,u,V with reflex sets {{w}},{{u}}, as in 761")

# R1: 6131 named control, residual region of the certificate.
w, e, u, V, q, h, d, f, x, z, a, b = 8, 10, 13, 40, 2, 5, 1, 6, 1, 35, 4, 4
gx, gy, S, T = room6131(w, e, u, V, q, h, d, f, x, z, a, b)
B, c, t, A = w - x, u - e, e - w, z - u
C, L, D = c + t, w - x + u - w, z - x
check(w * b > u * d and a < d + b and C < B and 2 * L < D <= 4 * L,
      "R1 6131 (8,10,13,40;2,5,1,6;1,35,4,4) lies in the certificate region")
vn = vertical_witness_numerators(w, u, x, z, a, d, b, G6.VERTICAL)
print("   R1 passing vertical witnesses (i,k,sigma,n):", vn)
for i_, k_, s_, n in vn:
    replay(6131, gx, gy, S, T, "v", n, f"R1 vertical ({i_},{k_},{s_})")
for k_, s_ in G6.HORIZONTAL:
    E, F, G = g6131(B, c, t, A, a, d, h, b, q, 0, 0, k_, s_)
    if 0 < E < h and G < h + d:
        n = s_ * (h + d + a - (s_ * (h - b) + 2 * h * k_))
        print(f"   R1 horizontal witness k={k_} sigma={s_}: E={E} F={F} G={G}")
        replay(6131, gx, gy, S, T, "h", n, f"R1 horizontal ({k_},{s_})")
# Window sufficiency in a fixed room: every (i,j,k,sigma) inside the windows hits.
cnt = bad = 0
U, M = h + d, q + h + d
for i_ in range(-3, 4):
    for j_ in range(-3, 4):
        for s_ in (1, -1):
            for k_ in range(-40, 41):
                E, F, G = g6131(B, c, t, A, a, d, h, b, q, i_, j_, k_, s_)
                if win6131(E, F, G, h, U, M, q):
                    cnt += 1
                    n = s_ * (h + d + a + 2 * U * i_ + 2 * M * j_ - (s_ * (h - b) + 2 * h * k_))
                    _, hp = OM.plans(6131, gx, gy, S, T)
                    bad += not hp.hit(n)
check(cnt > 0 and bad == 0, f"R1: all {cnt} in-window horizontal (i,j,k,sigma), |i|,|j|<=3, hit in onepass")

# R2: transfer-6131 p=24 room; vertical list empty; derived rounding choice.
w, e, u, V, q, h, d, f, x, z, a, b = 24, 47, 48, 768, 2, 9, 1, 2, 23, 384, 1, 8
gx, gy, S, T = room6131(w, e, u, V, q, h, d, f, x, z, a, b)
vp, vh = OM.plans(6131, gx, gy, S, T)[0].complete_list()
check(vp == 15360 and vh == [], f"R2 6131 p=24: vertical period {vp}, {len(vh)} hits")
B, c, t, A = w - x, u - e, e - w, z - u
C, L, l, D = c + t, B + c + t, B + t, z - x
U, M, Z = h + d, q + h + d, h + d + a
al, be = Fr(l, L), Fr(B, l)
check(C >= B and D > 2 * L, "R2 lies in the analytic case C>=B, D>2L")
# j: G at F=U nearest -q.  G(U) = beta U + tZ/l - 2 M beta j.
G0 = be * U + Fr(t * Z, l)
j_ = round((G0 + q) / (2 * M * be))
check(abs(G0 - 2 * M * be * j_ + q) <= M * be, f"R2 rounding gives j={j_}")
# I = F-window intersect pulled-back G-window.
lo = max(Fr(0), (-q - M - (G0 - 2 * M * be * j_)) / be + U)
hi = min(Fr(2 * U), (-q + M - (G0 - 2 * M * be * j_)) / be + U)
mid = (lo + hi) / 2
R0 = Fr(c * (Z + 2 * M * j_), L)
i_ = round((R0 - mid) / (2 * U * al))
R = R0 - 2 * U * al * i_
check(abs(R - mid) <= U * al and i_ == 0, f"R2 rounding gives i={i_}, I=({lo},{hi})")
Elo, Ehi = max(Fr(-h), (lo - R) / al), min(Fr(h), (hi - R) / al)
ks = [k for k in range(-400, 0) for E in [g6131(B, c, t, A, a, d, h, b, q, i_, j_, k, 1)[0]] if Elo < E < Ehi]
check(-248 in ks and (Ehi - Elo) > Fr(2 * h * L, D), f"R2 allowed E=({float(Elo):.3f},{float(Ehi):.3f}) contains k=-248; {len(ks)} sigma=+1 windings")
allhit = True
for k in ks:
    E, F, G = g6131(B, c, t, A, a, d, h, b, q, i_, j_, k, 1)
    allhit &= win6131(E, F, G, h, U, M, q)
    n = Z + 2 * U * i_ + 2 * M * j_ - ((h - b) + 2 * h * k)
    allhit &= OM.plans(6131, gx, gy, S, T)[1].hit(n)
check(allhit, f"R2: every winding in the allowed E interval is in-window and hits in onepass")
n = Z + 2 * M * 13 - ((h - b) + 2 * h * (-248))
check(n == 4786, f"R2 (j,i,k)=(13,0,-248) numerator {n}")
cont = replay(6131, gx, gy, S, T, "h", 4786, "R2 horizontal (13,0,-248)")

# R3: gate-geometry-review exact control (contacts exactly on gate lines).
w, e, u, V, q, h, d, f = 7, 12, 14, 16, 1, 3, 1, 2
x, z, a, b = 1, 15, 1, 2
gx, gy, S, T = room6131(w, e, u, V, q, h, d, f, x, z, a, b)
poly = polygon(6131, gx, gy)
shifted = [(px, py - q) for px, py in poly]
check(shifted == [(0, -1), (12, -1), (12, 0), (16, 0), (16, 3), (14, 3), (14, 4), (7, 4), (7, 6), (0, 6)],
      "R3 polygon equals the gate-geometry-review control vertices")
res, cont = trace(poly, T, (-14, 14), S)
cont_native = [(px, py - q) for px, py in cont]
check(res == "hit" and cont_native == [(12, 4), (7, -1)],
      f"R3 (-14,14) from (15,1): {res}, contacts {[fmt(p) for p in cont_native]} (roof at e, floor at w)")
E, F, G = g6131(w - x, u - e, e - w, z - u, a, d, h, b, q, 0, 1, 0, 1)
check(E == 2 and F == h + d and G == -q, f"R3 formulas: E={E}, F={F}=U, G={G}=-q with (i,j,k)=(0,1,0)")
check(OM.plans(6131, gx, gy, S, T)[1].hit(14), "R3 onepass horizontal hit at numerator 14")
res2, cont2 = trace(poly, T, (Fr(-14), Fr(-14, 3)), S)
check(res2 == "corner" and [(px, py - q) for px, py in cont2][-1] == (12, 0),
      f"R3 (-14,-14/3): {res2} at {fmt((cont2[-1][0], cont2[-1][1]-q))}, the reflex (e,0)")

# R4: 5111 named control, certificate region.
w, u, e, V, q, h, d, f, x, z, a, b = 8, 13, 20, 40, 2, 5, 1, 6, 1, 35, 4, 4
gx, gy, S, T = room5111(w, u, e, V, q, h, d, f, x, z, a, b)
B, C, t, A = w - x, u - w, e - u, z - e
L, K, D = B + C, B + C + t, z - x
U, M = h + d, q + h + d
check(w * b > u * d and a < d + b and C < B and 2 * L < D <= 4 * L and a * C > d * B and q < 6 * h,
      "R4 5111 (8,13,20,40;2,5,1,6;1,35,4,4) satisfies all seven residual inequalities")
vn = vertical_witness_numerators(w, u, x, z, a, d, b, G5.VERTICAL)
print("   R4 passing vertical witnesses (i,k,sigma,n):", vn)
for i_, k_, s_, n in vn:
    replay(5111, gx, gy, S, T, "v", n, f"R4 vertical ({i_},{k_},{s_})")
for i_, src in G5.HORIZONTAL.items():
    for k_, s_ in src:
        E, F, G = g5111(B, C, t, A, a, d, h, b, q, i_, 0, k_, s_)
        if win5111(E, F, G, h, U, q):
            n = s_ * (h + d + a + 2 * (q + h) * i_ - (s_ * (h - b) + 2 * h * k_))
            print(f"   R4 horizontal witness (i,k,sigma)=({i_},{k_},{s_}): E={E} F={F} G={G}")
            replay(5111, gx, gy, S, T, "h", n, f"R4 horizontal ({i_},{k_},{s_})")
cnt = bad = 0
for i_ in range(-3, 4):
    for j_ in range(-3, 4):
        for s_ in (1, -1):
            for k_ in range(-40, 41):
                E, F, G = g5111(B, C, t, A, a, d, h, b, q, i_, j_, k_, s_)
                if win5111(E, F, G, h, U, q):
                    cnt += 1
                    n = s_ * (h + d + a + 2 * (q + h) * i_ + 2 * M * j_ - (s_ * (h - b) + 2 * h * k_))
                    bad += not OM.plans(5111, gx, gy, S, T)[1].hit(n)
check(cnt > 0 and bad == 0, f"R4: all {cnt} in-window horizontal (i,j,k,sigma), |i|,|j|<=3, hit in onepass")

# R5: R4 with q=30=6h, the depth-bound threshold.
q = 30
gx, gy, S, T = room5111(w, u, e, V, q, h, d, f, x, z, a, b)
m, M, Z = q + h, q + U, U + a
delta = max(Fr(0), Fr(a * C, B) - d)
upper = h - delta + 2 * m - Fr(t * (Z - h + delta), L)
lower = h - Fr(t * (2 * m + Z - h), L)
check(q == 6 * h and upper > 2 * h, f"R5 q=6h: upper E endpoint {upper} > 2h={2*h} (strict at threshold)")
length = min(Fr(2 * h), Fr(2 * h) - max(Fr(0), lower))
check(length > Fr(2 * h * K, D), f"R5 clipped E length {length} > spacing {Fr(2*h*K, D)}")
ks = [k for k in range(-60, 60) if 0 < g5111(B, C, t, A, a, d, h, b, q, 1, 0, k, 1)[0] < 2 * h
      and win5111(*g5111(B, C, t, A, a, d, h, b, q, 1, 0, k, 1), h, U, q)]
check(-6 in ks, f"R5 sigma=+1, i=1, j=0 windings in all windows: {ks}")
n = Z + 2 * m - ((h - b) + 2 * h * (-6))
check(n == 139, f"R5 (i,j,k)=(1,0,-6) numerator {n}")
for k in ks:
    n = Z + 2 * m - ((h - b) + 2 * h * k)
    replay(5111, gx, gy, S, T, "h", n, f"R5 horizontal (1,0,{k})")
# Is R5 a vertical miss too? (Vertical geometry is unchanged by q.)
vp, vh = OM.plans(5111, gx, gy, S, T)[0].complete_list()
print(f"   R5 vertical list: period {vp}, {len(vh)} hits (vertical sweep does not see q)")

print(f"\nTOTAL {NPASS} PASS, {NFAIL} FAIL")
