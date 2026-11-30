"""Exact checks of the prescribed shrinking-door paths, without slope search."""
from fractions import Fraction as F
from math import floor


def fold(x, width):
    phase = x % (2 * width)
    return min(phase, 2 * width - phase)


def cov279(g):
    if g > F(1, 2):
        crossing = (F(1, 2) + 4 - g) / 2
        assert 2 - g < crossing < 2
        return 0
    n = floor((F(1, 2) + g) / (2 * g)) + 1
    travel = 2 * n - 1
    delta = (F(1, 2) + g) / (travel + 1)
    slope = 2 - delta
    gap = g - delta
    assert g / 2 <= delta < g
    x = lambda t: F(1, 2) + slope * t
    upward = travel % 4 == 1
    assert F(0) < x(travel) % 4 < 2
    crossing = fold(x(travel), 2)
    assert crossing == 2 - gap and 2 - g < crossing < 2
    assert crossing + slope == 4 - g
    for t in range(1, travel, 2):
        at_top = (t % 4 == 1) == upward
        physical = fold(x(t), 2)
        assert 0 < physical < 2
        if at_top:
            assert physical < 2 - g
    return (travel - 1) // 2


def rectangle_return(W, H, x0, y0, slope, h, g):
    # Four signs are the source's horizontal and vertical launch choices.
    q = (H * slope / W).denominator
    period = 2 * q * H
    gamma = W / q
    assert h < period
    for start in (x0, -x0):
        for first in (H - y0, H + y0):
            for i in range(q):
                d0 = first + 2 * H * i
                theta = (start + d0 * slope - W) % (2 * W)
                if theta <= gamma:
                    break
            else:
                continue
            break
        else:
            continue
        break
    else:
        raise AssertionError("no compatible resonant phase")
    d = d0
    if theta:
        d += period * max(0, floor((h * theta / g - d0) / period) + 1)
    delta = (theta + g) / (d + h)
    s = slope - delta
    u = g - h * delta
    assert s > 0 and 0 < u < g
    assert (start + d * s) % (2 * W) == W - u
    assert (g - u) + h * s == h * slope
    j = 1
    while d - j * H > 0:
        x = fold(start + (d - j * H) * s, W)
        assert 0 < x < W
        if j % 2 == 0:
            assert x < W - g
        j += 1
    return theta, d


for g in map(F, ('1','3/4','1/2','1/3','1/10','1/101','1/1000','2/2027')):
    print('cov279', g, 'earlier horizontal-wall contacts', cov279(g))

# Distinct controls for a nonintegral return ratio, an exactly aligned launch,
# and a source on the boundary between the two choices of phase.
for data in ((3,2,'1/3',1,'9/4',5),(3,2,'3/4',1,'9/4',5),
             (2,2,1,1,2,1)):
    args = [F(value) for value in data]
    theta, travel = rectangle_return(*args, F(1,1000))
    print('rectangle', data, 'phase', theta, 'vertical travel', travel)
