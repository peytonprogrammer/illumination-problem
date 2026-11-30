"""Construct moving-wall rays and verify them against both physical polygons."""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import runpy

integer_arm = runpy.run_path(str(Path(__file__).with_name("doorway-long-arm.py")))
trace = integer_arm["trace"]
rows = integer_arm["first_strip"](3, 2)


def prior_tip_rows(n):
    cycles, index = divmod(n-1, 8)
    return 2*cycles+sum(i == 2 for i, _, _, _ in rows[:index])


def launch(a, g, lam, eps, source):
    x, y = source
    tau, bias = lam*g, (1+lam)*g
    for r, (i, j, sx, sy) in enumerate(rows, 1):
        width = a+eps if i == 2 else a
        px, py = x-i*a, y-j*a
        if not (0 <= px <= width and 0 <= py <= a):
            continue
        rx = px if sx == 1 else width-px
        ry = py if sy == 1 else a-py
        if rx-ry <= (width-a)/2:
            break
    else:
        raise AssertionError("no compatible signed tile")

    w = a+ry-rx
    d0 = r*a+ry
    eta = eps/(4*a)
    numerator = w+bias+((d0+4)/(4*a)-prior_tip_rows(r))*eps
    k = 1+floor((numerator/(tau/3+eta)-4-d0)/(8*a))
    n = r+8*k
    d = n*a+ry
    delta = numerator/(d+4)-eta
    assert k >= 0 and tau/4 < delta < tau/3
    e = 4*delta-tau
    u = g-e
    assert delta*d-u+prior_tip_rows(n)*eps == w

    # The proof permits a formal convex reflection. Remove its return excursion.
    event = None
    for m in range(1, n+1):
        height = m*a
        xi = a-(height*delta-u+prior_tip_rows(m)*eps)
        assert -a+g < xi < a
        if xi == 0 and m % 8 in (2, 6):
            assert 0 < 2*height-d < height
            return 2*height-d, delta, -sx, -sy, ("convex", m)
        if xi == 0 and m % 8 in (1, 3):
            event = ("smooth", m)
    return d, delta, sx, sy, event


def check(a, g, lam, c, source):
    a, g, lam, c = map(F, (a, g, lam, c))
    eps = c*g
    assert a >= 4 and 1 <= lam <= 2
    assert (0 < g <= F(1, 24) and abs(eps) <= g) or (
        0 < g <= F(1, 128) and eps >= 0 and 64*eps*eps <= a*a*g)
    source = tuple(map(F, source))
    d, delta, sx, sy, event = launch(a, g, lam, eps, source)
    for trimmed in (False, True):
        # The former polygon builder sets the physical arm length to p*a.
        walls = integer_arm["walls"](3+eps/a, 2, a, g, trimmed)
        hits = trace(g, False, (2-g-lam*g, 5), (sx*(1-delta), F(sy)),
                     d, 4, 4*delta-lam*g, source=(2-source[0], 3-source[1]),
                     walls=walls)
        assert hits == [0, 1, 0]
    return event


def forced_contact(m, c, expected):
    a, lam, c = F(4), F(1), F(c)
    ratio = F(1, 3)-F(1, 4*m)
    g = a/((m*a+4)*ratio-2+prior_tip_rows(m)*c)
    eps, delta = c*g, ratio*g
    y = F(1, 4)
    d0 = 4*a-y
    k = floor((2*a-y+2*g-F(1, 2)-(d0+4)*delta)/(8*a*delta+2*eps))
    x = 2*a-y+2*g-(d0+8*a*k+4)*delta-2*k*eps
    assert check(a, g, lam, c, (x, y)) == (expected, m)


if __name__ == "__main__":
    count = 0
    for c in (-1, F(-2, 5), 0, F(3, 7), 1):
        a, g = F(4), F(1, 24)
        for lam in (1, F(3, 2), 2):
            for source in ((g*g, g), (3*a+c*g-g*g, g), (g, 2*a-g),
                           (a-g, a+g), (a, a/2), (2*a, a/2), (a/2, a),
                           (2*a+(a+c*g)/2, a/2)):
                check(a, g, lam, c, source)
                count += 1
    for a, g, c in ((F(13, 2), F(1, 129), F(-4, 5)), (F(8), F(1, 257), F(5, 6))):
        check(a, g, 1, c, (3*a+c*g-g/5, a/3))
        count += 1
    for g, c in ((F(1, 256), 8), (F(1, 1024), 16)):
        for pt in ((g, g*g), (12+c*g-g/10, 2), (1, 8-g), (12+c*g/2, 1)):
            check(4, g, 2, c, pt)
            count += 1
    forced_contact(246, -1, "convex")
    forced_contact(243, 1, "smooth")
    count += 2
    print(f"{count} inputs, {2*count} physical-wall replays passed, including both exact contacts.")
