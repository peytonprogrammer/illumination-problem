"""Independent checks for the review of ferrers-clearance.md (d261).

Part A re-encodes each inequality step from the note's text with Z3 and cvc5,
checks that every hypothesis set is satisfiable, and adds end-to-end
implications that chain the note's steps.
Part B builds five named lattice rooms in the residual placement, applies the
note's case analysis to choose a chord, and traces it with an exact rational
billiard tracer on the polygon.
"""
import multiprocessing as mp
import time
from fractions import Fraction as Fr
from math import floor

import z3
from cvc5 import pythonic as cv

T0 = time.process_time()
FAILS = []


def report(name, ok, extra=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}{('  ' + extra) if extra else ''}", flush=True)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- Part A
def _solve(tag, build, negate, q):
    lib = z3 if tag == "z3" else cv
    hyps, goal = build(lib)
    s = lib.SolverFor("QF_NRA")
    s.add(*hyps)
    if negate:
        s.add(lib.Not(goal))
    q.put(str(s.check()))


def solve(tag, build, negate, limit=30):
    """Run one solver call in a child process with a hard wall-clock limit."""
    ctx = mp.get_context("fork")
    q = ctx.Queue()
    pr = ctx.Process(target=_solve, args=(tag, build, negate, q))
    pr.start()
    pr.join(limit)
    if pr.is_alive():
        pr.kill()
        pr.join()
        return f"timeout>{limit}s"
    return q.get() if not q.empty() else "crash"


def smt(name, build):
    """Check hyps & not goal unsat in Z3 and cvc5, and hyps sat in Z3."""
    rz, rc = solve("z3", build, True), solve("cvc5", build, True)
    sat_h = solve("z3", build, False)
    ok = rz == "unsat" and rc == "unsat" and sat_h == "sat"
    report(f"SMT {name}", ok, f"negation z3={rz} cvc5={rc}; hypotheses {sat_h}")


def V(lib, names):
    return lib.Reals(names)


def a1(L):
    T, F, X, Y = V(L, "T F X Y")
    return [T > 0, F > 0, T * F >= 1], L.Or(X - Y + F - 1 >= 0, Y - X + T - 1 >= 0)


def a2(L):
    T, F, X = V(L, "T F X")
    return [F > 0, F < 1, T * F >= 1, X * F <= 1], X <= T


def a3(L):
    # 2(1-F)/(1+F) + 2c^2/(mF+c) >= m(1-F), every c>0, 0<F<1.
    c, F = V(L, "c F")
    m = 1 + c
    return [c > 0, F > 0, F < 1], 2 * (1 - F) / (1 + F) + 2 * c * c / (m * F + c) >= m * (1 - F)


def a4(L):
    # min(A0 Z, B0) - 2wZ/(2+Z) <= max(0, B0(2A0+B0-2w)/(2A0+B0)) for Z>=0.
    A, B, w, Z = V(L, "A B w Z")
    g = L.If(A * Z <= B, A * Z, B) - 2 * w * Z / (2 + Z)
    bound = B * (2 * A + B - 2 * w) / (2 * A + B)
    return [A > 0, B > 0, w > 0, Z >= 0], L.Or(g <= 0, g <= bound)


def a5(L):
    # U identity and U <= s(2c-f) - l(w-1); U>0 => f<2c, w<m.
    s, c, w, f = V(L, "s c w f")
    l, m = 1 + s, 1 + c
    A0, B0 = s * m, (w + c) * (1 - s) - s * f
    U = 2 * A0 + B0 - 2 * w
    hyp = [s > 0, s < 1, c > 0, c < 1, w > 1, f > 0, U > 0, B0 > 0]
    goal = L.And(U == l * m - 2 - s * f - l * (w - 1),
                 U <= s * (2 * c - f) - l * (w - 1),
                 f < 2 * c, w < m)
    return hyp, goal


def a5b(L):
    # U>0, B0>0 => formula (3) = B0 U/(2A0+B0) <= s(1-s)(2c-f), denominators cleared.
    s, c, w, f = V(L, "s c w f")
    m = 1 + c
    A0, B0 = s * m, (w + c) * (1 - s) - s * f
    U = 2 * A0 + B0 - 2 * w
    hyp = [s > 0, s < 1, c > 0, c < 1, w > 1, f > 0, U > 0, B0 > 0]
    return hyp, B0 * U <= s * (1 - s) * (2 * c - f) * (2 * A0 + B0)


def a6(L):
    # 2ct/(l+t) >= s(1-s)(2c-f) when tf>=sc, 0<s<1, 0<f<2c.
    s, c, t, f = V(L, "s c t f")
    l = 1 + s
    return ([s > 0, s < 1, c > 0, t > 0, f > 0, f < 2 * c, t * f >= s * c],
            2 * c * t / (l + t) >= s * (1 - s) * (2 * c - f))


def a7(L):
    # Exactly one large, end to end: Delta <= sm(Y-F0) <= RHS of (2).
    s, c, t, f, p, q, w = V(L, "s c t f p q w")
    l, m = 1 + s, 1 + c
    H, Q = t + p, f + q
    X, Y = H / l, Q / m
    T0, F0 = t * m / (c * l), f * l / (s * m)
    hyp = [s > 0, s < 1, c > 0, t > 0, f > 0, p > 0, q > 0, w > 1,
           t * f >= s * c, X >= 1, Y < 1, F0 < Y, X * F0 > 1]
    rhs = 2 * w * (X - 1) / (X + 1) + 2 * c * t / (l + t)
    return hyp, s * m * (Y - F0) <= rhs


def a8(L):
    # Both large, vertical margin >= 0, end to end, with Delta bounded by
    # both terms of (1).  Delta is a free variable.
    s, c, t, f, p, q, w, Dl = V(L, "s c t f p q w Dl")
    l, m = 1 + s, 1 + c
    H, Q = t + p, f + q
    X, Y = H / l, Q / m
    F0 = f * l / (s * m)
    B0 = (w + c) * (1 - s) - s * f
    hyp = [s > 0, s < 1, c > 0, c < 1, t > 0, f > 0, p > 0, q > 0, w > 1,
           t * f >= s * c, X >= 1, Y >= 1, X - Y + F0 - 1 >= 0,
           Dl >= 0, Dl <= s * m * (X - 1), Dl <= B0]
    rhs = 2 * w * (X - 1) / (X + 1) + 2 * c * t / (l + t)
    return hyp, Dl <= rhs


def a9(L):
    # Small totals with T0,F0>1: direct line clears every gate.
    s, c, t, f, p, q = V(L, "s c t f p q")
    l, m = 1 + s, 1 + c
    H, Q = t + p, f + q
    k = (m + Q) / (l + H)
    hyp = [s > 0, c > 0, t > 0, f > 0, p > 0, q > 0, H < l, Q < m,
           t * m > c * l, f * l > s * m]
    return hyp, L.And(p * q < 1, H * Q < l * m, p * k < 1, q < k)


def a10(L):
    # Identity behind (2): w + J(l+t)/(2l) - u >= 2w(l+t)/(l+H)
    # iff Delta <= 2w(X-1)/(X+1) + 2ct/(l+t), J = 2u - Delta, u = w+c.
    s, c, t, w, H, Dl = V(L, "s c t w H Dl")
    l = 1 + s
    u = w + c
    J = 2 * u - Dl
    X = H / l
    lhs = w + J * (l + t) / (2 * l) - u - 2 * w * (l + t) / (l + H)
    rhs = 2 * w * (X - 1) / (X + 1) + 2 * c * t / (l + t) - Dl
    return [s > 0, c > 0, t > 0, w > 0, H > 0], lhs * 2 * l / (l + t) == rhs


def a11(L):
    # X >= 1 makes the J/alpha term exceed the comparison value when J > u.
    s, t, w, c, H, J = V(L, "s t w c H J")
    l = 1 + s
    u = w + c
    return ([s > 0, t > 0, w > 0, c > 0, H >= l, J > u],
            J * (l + t) / l > 2 * w * (l + t) / (l + H))


for name, b in [("change of sweep (margins sum)", a1),
                ("mixed totals zero winding", a2),
                ("mixed totals switch bound (as stated)", a3),
                ("both large: excess formula (3), both sides of switch", a4),
                ("positive surplus: identity, U<=s(2c-f)-l(w-1), f<2c, w<m", a5),
                ("positive surplus: formula (3) <= s(1-s)(2c-f)", a5b),
                ("retained term pays s(1-s)(2c-f)", a6),
                ("END-TO-END exactly one large, X>1/F0", a7),
                ("END-TO-END both large, vertical margin", a8),
                ("small totals: direct line clears all gates", a9),
                ("identity: third first-window term <=> (2)", a10),
                ("J/alpha term exceeds comparison at X>=1", a11)]:
    smt(name, b)


# ---------------------------------------------------------------- Part B
class Room:
    """Ferrers room: widths w<u<v<W (top to bottom), heights c,d,e,h."""

    def __init__(self, widths, heights):
        self.w, self.u, self.v, self.W = map(Fr, widths)
        self.c, self.d, self.e, self.h = map(Fr, heights)
        w, u, v, W = self.w, self.u, self.v, self.W
        y1 = self.h
        y2, y3 = y1 + self.e, y1 + self.e + self.d
        self.top = y3 + self.c
        self.verts = [(Fr(0), Fr(0)), (W, Fr(0)), (W, y1), (v, y1), (v, y2), (u, y2),
                      (u, y3), (w, y3), (w, self.top), (Fr(0), self.top)]
        self.reflex = [(v, y1), (u, y2), (w, y3)]

    def transpose(self):
        w, u, v, W = self.w, self.u, self.v, self.W
        h, e, d = self.h, self.e, self.d
        return Room((h, h + e, h + e + d, self.top), (W - v, v - u, u - w, w))


def trace(room, P, dirv, target, cap=200000):
    """Exact billiard trace. Returns (status, reflections)."""
    x, y = P
    dx, dy = dirv
    assert dx != 0 and dy != 0
    V_ = room.verts
    edges = [(V_[i], V_[(i + 1) % len(V_)]) for i in range(len(V_))]
    vset = set(V_)
    for n in range(cap):
        best = None
        for (a, b) in edges:
            if a[0] == b[0]:  # vertical edge
                tt = (a[0] - x) / dx
                if tt <= 0:
                    continue
                yy = y + tt * dy
                if min(a[1], b[1]) <= yy <= max(a[1], b[1]):
                    if best is None or tt < best[0]:
                        best = (tt, (a[0], yy), "v")
            else:
                tt = (a[1] - y) / dy
                if tt <= 0:
                    continue
                xx = x + tt * dx
                if min(a[0], b[0]) <= xx <= max(a[0], b[0]):
                    if best is None or tt < best[0]:
                        best = (tt, (xx, a[1]), "h")
        tt, hit, kind = best
        # target on this segment?
        tx, ty = target
        st = (tx - x) / dx
        if st > 0 and y + st * dy == ty and st < tt:
            return "reached", n
        if hit in vset:
            return f"vertex {hit}", n
        x, y = hit
        if kind == "v":
            dx = -dx
        else:
            dy = -dy
    return "cap", cap


def nearest(r):
    """All integers nearest to rational r (two on a tie)."""
    f = floor(r)
    a, b = abs(r - f), abs(f + 1 - r)
    return [f] if a < b else ([f + 1] if b < a else [f, f + 1])


def params(R, S, T):
    x, ys = S
    z, yt = T
    B, b = R.w - x, R.h - yt
    a = ys - (R.h + R.e + R.d)
    s, c = R.e / b, (R.u - R.w) / B
    t, f = R.d / b, (R.v - R.u) / B
    p, q = a / b, (z - R.v) / B
    l, m = 1 + s, 1 + c
    H, Q = t + p, f + q
    return dict(s=s, c=c, t=t, f=f, p=p, q=q, l=l, m=m, H=H, Q=Q, X=H / l, Y=Q / m,
                T0=t * m / (c * l), F0=f * l / (s * m), w=R.w / B, a=a, b=b, B=B)


def chord(R, S, T, i, j, window):
    """Pick a source image with E in the open window (lo,hi) and return the
    physical direction and the gate values. Uses ferrers-route formulas."""
    x, ys = S
    z, yt = T
    b = R.h - yt
    a = ys - (R.h + R.e + R.d)
    l, L = R.e + b, R.d + R.e + b
    D = a + L
    tgt = z + 2 * R.u * i + 2 * R.v * j
    lo, hi = window
    mid = (lo + hi) / 2
    best = None
    for sg in (1, -1):
        # E = (L sigma + a tgt)/D, sigma = sg x + 2wk; choose k nearest to mid
        k0 = floor(((mid * D - a * tgt) / L - sg * x) / (2 * R.w))
        for k in range(k0 - 2, k0 + 3):
            sig = sg * x + 2 * R.w * k
            E = (L * sig + a * tgt) / D
            if lo < E < hi and (best is None or abs(E - mid) < abs(best[2] - mid)):
                best = (sg, sig, E)
    if best is None:
        return None
    sg, sig, E = best
    kap = (tgt - sig) / D
    F = E + R.d * kap - 2 * R.u * i
    G = F + R.e * kap - 2 * R.v * j
    return dict(dir=(sg * kap, Fr(-1)), E=E, F=F, G=G, sigma=sig, i=i, j=j)


def rounding_sweep(R, S, T):
    """The note's test 3 construction on the vertical axis."""
    x, ys = S
    z, yt = T
    b = R.h - yt
    l, L = R.e + b, R.d + R.e + b
    al = l / L
    out = []
    for j in nearest(R.e * z / (2 * R.v * b)):
        cen = (2 * R.v * b * j - R.e * z) / b
        rad = l * R.v / b
        I = (max(-R.u, cen - rad), min(R.u, cen + rad))
        J = I[1] - I[0]
        R0 = R.d * (z + 2 * R.v * j) / L
        midI = (I[0] + I[1]) / 2
        for i in nearest((R0 - midI) / (2 * R.u * al)):
            Ri = R0 - 2 * R.u * i * l / L
            K = (max(-R.w, (I[0] - Ri) / al), min(R.w, (I[1] - Ri) / al))
            out.append((j, i, J, K))
    return out


def run_room(name, R, S, T, note=""):
    print(f"\n== {name}: widths {R.w,R.u,R.v,R.W} heights {R.c,R.d,R.e,R.h} S={S} T={T} {note}")
    pr = params(R, S, T)
    show = {k: pr[k] for k in ("s", "c", "t", "f", "X", "Y", "T0", "F0", "w")}
    print("   scaled:", {k: (str(v_) + f" ~{float(v_):.4g}") for k, v_ in show.items()})
    report(f"{name}: residual placement, tf>sc",
           0 < S[0] < R.w and R.h + R.e + R.d < S[1] < R.top and R.v < T[0] < R.W and 0 < T[1] < R.h
           and pr["t"] * pr["f"] > pr["s"] * pr["c"])
    X, Y, T0, F0, s, c = pr["X"], pr["Y"], pr["T0"], pr["F0"], pr["s"], pr["c"]
    # Case analysis exactly as in the note.
    if Y <= min(1 / T0, F0):
        branch, axis = "vertical zero-winding test", "V"
    elif X <= min(1 / F0, T0):
        branch, axis = "horizontal zero-winding test", "H"
    elif X < 1 and Y < 1:
        branch, axis = "small totals: direct line", "D"
    elif (X >= 1) != (Y >= 1):
        axis = "V" if X >= 1 else "H"
        branch = f"exactly one large, rounding sweep on {axis}"
    else:
        axis = "V" if X - Y + F0 - 1 >= 0 else "H"
        branch = f"both large, rounding sweep on {axis}"
    print("   branch:", branch)
    RR, SS, TT = (R, S, T)
    if axis == "H":
        RR, SS, TT = R.transpose(), (T[1], T[0]), (S[1], S[0])
    if axis == "D":
        d = (T[0] - S[0], T[1] - S[1])
        st, n = trace(R, S, d, T)
        report(f"{name}: direct line reaches T, no corner contact", st == "reached", f"{st}, {n} reflections")
        return
    if "zero-winding" in branch:
        ch = chord(RR, SS, TT, 0, 0, (-RR.w, RR.w))
        cands = [(0, 0, None, (-RR.w, RR.w), ch)]
    else:
        qq = params(RR, SS, TT)
        B0 = (qq["w"] + qq["c"]) * (1 - qq["s"]) - qq["s"] * qq["f"]
        U = 2 * qq["s"] * qq["m"] + B0 - 2 * qq["w"]
        rhs2 = 2 * qq["w"] * (qq["X"] - 1) / (qq["X"] + 1) + 2 * qq["c"] * qq["t"] / (qq["l"] + qq["t"])
        bnd1 = min(max(0, qq["s"] * qq["m"] * (qq["Y"] - qq["F0"])), max(0, B0))
        print(f"   sweep frame: s={qq['s']} c={qq['c']} Z={float(qq['X']-1):.4g} B0={float(B0):.4g} "
              f"U={float(U):.4g} (positive means retained term is needed)")
        cands = []
        for (j, i, J, K) in rounding_sweep(RR, SS, TT):
            Delta = (2 * RR.u - J) / qq["B"]
            gap = 2 * max(SS[0], RR.w - SS[0]) * (RR.d + RR.e + qq["b"]) / (qq["a"] + RR.d + RR.e + qq["b"])
            print(f"   j={j} i={i}: Delta={float(Delta):.5g} bound(1)={float(bnd1):.5g} RHS(2)={float(rhs2):.5g} "
                  f"|K|={float(K[1]-K[0]):.5g} max image gap={float(gap):.5g}")
            report(f"{name}: j={j} Delta <= bound (1) <= RHS (2), |K| > gap",
                   Delta <= bnd1 <= rhs2 and K[1] - K[0] > gap)
            cands.append((j, i, J, K, chord(RR, SS, TT, i, j, K)))
    for (j, i, J, K, ch) in cands:
        assert ch is not None, "no source image in window"
        print(f"   chord i={ch['i']} j={ch['j']} sigma={ch['sigma']} gates E={ch['E']} F={ch['F']} G={ch['G']}")
        ok_g = abs(ch["E"]) < RR.w and abs(ch["F"]) < RR.u and abs(ch["G"]) < RR.v
        st, n = trace(RR, SS, ch["dir"], TT)
        report(f"{name}: chord (i,j)=({i},{j}) strict gates, reaches target in sweep frame",
               ok_g and st == "reached", f"{st}, {n} reflections")
        if axis == "H":  # map back: trace in the original room from T to S
            dxp, dyp = ch["dir"]
            st2, n2 = trace(R, T, (dyp, dxp), S)
            report(f"{name}: same chord mapped back to original room, T to S", st2 == "reached",
                   f"{st2}, {n2} reflections")


# R1: the note's own switch-point room, retraced with the polygon tracer.
run_room("R1 note example", Room((441, 756, 1001, 2100), (900, 280, 210, 630)),
         (Fr(21), Fr(1908)), (Fr(2002), Fr(210)), "(author's switch point, X=Y)")

# R2: very unequal apertures s=1/20 << c=99/100, both large, U>0, near switch.
run_room("R2 unequal s<<c", Room((105, 204, 224, 4475), (2111, 30, 5, 101)),
         (Fr(5), Fr(101 + 5 + 30 + 2110)), (Fr(4474), Fr(1)), "(s=1/20, c=99/100)")

# R3: transpose of an unequal room so that the horizontal sweep is the selected
# one, with s' = 1/25 in the sweep frame and c' = 49/50.
R3c = Room((103, 201, 211, 5212), (2600, 50, 4, 101))  # canonical sweep frame
S3c, T3c = (Fr(3), Fr(101 + 4 + 50 + 2581)), (Fr(5211), Fr(1))
R3 = R3c.transpose()
run_room("R3 unequal, horizontal", R3, (T3c[1], T3c[0]), (S3c[1], S3c[0]),
         "(transposed: sweep frame s'=1/25, c'=49/50)")

# R4: exactly one large total, X > 1/F0 (the switch-bound subcase).
run_room("R4 one large", Room((15, 20, 22, 33), (31, 13, 5, 11)), (Fr(5), Fr(59)), (Fr(32), Fr(1)))

# R5: small totals with T0, F0 > 1, direct line.
run_room("R5 small totals", Room((12, 17, 24, 32), (9, 6, 5, 11)), (Fr(2), Fr(30)), (Fr(31), Fr(1)))

print(f"\nCPU seconds: {time.process_time() - T0:.1f}")
print("FAILS:", FAILS if FAILS else "none")
