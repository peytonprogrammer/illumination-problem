"""Review of the mask-8051 transfer: replay 761 window witnesses in the 8051 checker.

Five hand-picked 8051 rooms, exact integers. For each room, build the auxiliary
761 room by reflection y' = Y3 - y, enumerate the window witnesses of the 761
proof (vertical |E|<w, |F|<u; horizontal |E'|<h, 0<F'<U), replay each in
onepass.sweep (761 room) and in onepass_masks.plans (8051 room, native frame,
horizontal numerator negated). For small rooms, also compare complete lists.
"""
import sys
from fractions import Fraction as Fr
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "d238-w10-theorem"))
import onepass as P761
import onepass_masks as OM

NPASS = NFAIL = 0


def check(ok, msg):
    global NPASS, NFAIL
    NPASS += bool(ok)
    NFAIL += not ok
    print(("PASS " if ok else "FAIL ") + msg)


def aux761(gx, gy, S, T):
    c, g1, g2, g3 = gx
    y0, y1, y2, y3 = gy
    w, u, V = c + g1, c + g1 + g2, c + g1 + g2 + g3
    f, d, h, q = y0, y1, y2, y3
    Y2 = y0 + y1
    (sx, sy), (tx, ty) = S, T
    return dict(c=c, w=w, u=u, V=V, q=q, h=h, d=d, f=f, x=sx, z=tx, a=f - sy, b=ty - Y2)


def inequalities(r):
    w, u, x, z, a, d, b, h = (r[k] for k in "w u x z a d b h".split())
    L = d + b
    Lp, bp, dp, Dp = u - x, w - x, u - w, z - x
    return (w * b > u * d, a < L, Dp <= 2 * Lp, dp <= 3 * bp)


def window_witnesses(r, R=40):
    w, u, x, z, a, d, b, h = (r[k] for k in "w u x z a d b h".split())
    U = h + d
    out = []
    D, L = a + d + b, d + b
    for i in range(-R, R + 1):
        for k in range(-R, R + 1):
            for sg in (1, -1):
                s = sg * x + 2 * k * w
                E = Fr(L * s + a * (z + 2 * u * i), D)
                F = Fr(b * s + (a + d) * z - 2 * b * u * i, D)
                if abs(E) < w and abs(F) < u:
                    out.append(("v", (i, k, sg), sg * (z + 2 * u * i - s), E, F))
    # Horizontal by the proof's substitution.
    hw, hu, hx, hz, ha, hd, hb = h, U, h - (r["b"]), U + a, z - u, u - w, w - x
    D, L = ha + hd + hb, hd + hb
    for i in range(-R, R + 1):
        for k in range(-R, R + 1):
            for sg in (1, -1):
                s = sg * hx + 2 * k * hw
                E = Fr(L * s + ha * (hz + 2 * hu * i), D)
                F = Fr(hb * s + (ha + hd) * hz - 2 * hb * hu * i, D)
                if abs(E) < hw and 0 < F < hu:
                    out.append(("h", (i, k, sg), sg * (hz + 2 * hu * i - s), E, F))
    return out


def args761(r):
    return [r[k] for k in "w u V q h d f x z a b".split()]


def room(name, gx, gy, S, T, full_lists):
    r = aux761(gx, gy, S, T)
    rank = "x<c" if r["x"] < r["c"] else ("x=c" if r["x"] == r["c"] else "x>c")
    print(f"\n== {name}: 8051 gx={gx} gy={gy} S={S} T={T}")
    print(f"   aux 761 (w,u,V;q,h,d,f;x,z,a,b) = {tuple(args761(r))}, c={r['c']}, rank {rank}")
    ineq = inequalities(r)
    print(f"   inequalities 1-4 hold: {ineq}")
    v, hp = OM.plans(8051, gx, gy, S, T)
    W = window_witnesses(r)
    nv = sum(1 for t in W if t[0] == "v")
    nh = len(W) - nv
    w761 = args761(r)
    D = r["a"] + r["d"] + r["b"]
    Dh = r["z"] - r["x"]
    vsegs = [(0, r["w"], r["a"], {r["w"]}), (0, r["u"], r["d"], {r["u"]}), (0, r["V"], r["b"], set())]
    U = r["h"] + r["d"]
    hsegs = [(0, r["h"], r["z"] - r["u"], {r["h"]}), (0, U, r["u"] - r["w"], {0, U}),
             (-r["q"], U + r["f"], r["w"] - r["x"], set())]
    ok761 = all(P761.sweep(vsegs if t[0] == "v" else hsegs, r["x"] if t[0] == "v" else r["h"] - r["b"],
                           r["z"] if t[0] == "v" else U + r["a"], t[2], D if t[0] == "v" else Dh) for t in W)
    ok8051 = all((v.hit(t[2]) if t[0] == "v" else hp.hit(-t[2])) for t in W)
    check(len(W) > 0, f"{name}: {nv} vertical and {nh} horizontal window witnesses (|i|,|k|<=40)")
    check(ok761, f"{name}: every window witness hits in the 761 aux room (onepass.sweep)")
    check(ok8051, f"{name}: every window witness hits in the 8051 room (onepass_masks, horizontal n negated)")
    if nh:
        t = next(t for t in W if t[0] == "h")
        # Height of the straight terminal leg where it meets x' = c, if x < c.
        Fp, x, w, c = t[4], r["x"], r["w"], r["c"]
        if x < c:
            yc = Fp + (U + r["a"] - Fp) * Fr(w - c, w - x)
            print(f"   sample horizontal witness {t[1]} n761={t[2]}: F'={Fp}, height at x'=c is {yc}")
            check(0 < yc < U + r["f"], f"{name}: terminal leg crosses x'=c strictly above (c,0)")
        else:
            print(f"   sample horizontal witness {t[1]} n761={t[2]}: F'={Fp}")
    if full_lists:
        (Pv, vh), (Ph, hh), _ = P761.lists(*w761)
        (Pv8, vh8), (Ph8, hh8), _ = OM.lists(8051, gx, gy, S, T)
        check(Pv == Pv8 and vh == vh8, f"{name}: complete vertical lists agree, period {Pv}, hits {len(vh)}")
        # Compare over a common period; the 8051 native numerator is -n.
        P = Ph * Ph8 // gcd(Ph, Ph8)
        s761, s8051 = set(hh), set(hh8)
        in761 = {n for n in range(P) if n % Ph in s761}
        in8051 = {n for n in range(P) if (-n) % Ph8 in s8051}
        lost = sorted(in761 - in8051)
        gained = in8051 - in761
        win = {t[2] % P for t in W if t[0] == "h"}
        check(win <= in761 and win <= in8051, f"{name}: horizontal window witnesses lie in both complete lists")
        print(f"   horizontal over common period {P}: 761 hits {len(in761)}, 8051 hits {len(in8051)},"
              f" 761-only {len(lost)}, 8051-only {len(gained)}")
        if lost:
            print(f"   first 761-only horizontal numerators: {lost[:4]}")
        # Every 761 horizontal hit that crosses x'=w physically in (0,U) and then
        # runs straight to S must also hit in 8051. This is the transfer step.
        straight = []
        for n in in761:
            pos, vel = (r["h"] - r["b"]) * Dh, n
            for lo, hi, t, _ in hsegs[:2]:
                Wd = (hi - lo) * Dh
                qq = pos - lo * Dh + vel * t
                m = qq % (2 * Wd)
                if (qq // Wd) % 2:
                    vel = -vel
                pos = lo * Dh + (m if m <= Wd else 2 * Wd - m)
            if 0 < pos < U * Dh and pos + vel * (r["w"] - r["x"]) == (U + r["a"]) * Dh:
                straight.append(n)
        check(straight and all(n in in8051 for n in straight),
              f"{name}: all {len(straight)} straight-terminal 761 horizontal hits also hit in 8051;"
              f" every 761-only hit bends in the last strip")
    return r


if __name__ == "__main__":
    rooms = [
        # name, gx, gy, S, T, full lists
        ("A R1x2 c=3", (3, 5, 2, 8), (4, 2, 8, 2), (2, 2), (16, 12), True),
        ("B R4x2 c=1", (1, 3, 8, 6), (6, 2, 10, 2), (2, 2), (16, 16), True),
        ("C R4x2 c=2", (2, 2, 8, 6), (6, 2, 10, 2), (2, 2), (16, 16), True),
        ("D R2 c=10", (10, 14, 6, 1770), (6, 5, 16, 2), (1, 2), (90, 26), False),
        ("E R2x2 c=2", (2, 46, 12, 3540), (12, 10, 32, 4), (2, 4), (180, 52), False),
    ]
    for args in rooms:
        room(*args)
    print(f"\n{NPASS} PASS, {NFAIL} FAIL")
