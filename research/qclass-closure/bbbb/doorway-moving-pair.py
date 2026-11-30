"""Construct the prescribed launch and replay it against all physical walls."""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import runpy

trace = runpy.run_path(str(Path(__file__).with_name("doorway-offset.py")))["trace"]


def launch(g, lam, source):
    x, y = source
    first = 3-y
    d0, opposite = first, first+6
    theta = (x+d0-2) % 4
    if not 1 <= theta <= 3:
        d0, opposite = opposite, d0
        theta = (theta+2) % 4

    delta_min = (lam+F(1, 8))*g/4
    delta_max = (lam+F(1, 4))*g/4
    margin = 2-theta+opposite*delta_min
    complement = margin < 6*delta_min
    if complement:
        theta, d0, opposite = 4-theta, 12-d0, 12-opposite
    assert 2-theta+opposite*delta_min >= 6*delta_min > g

    numerator = theta+(1+lam)*g
    k = 1+floor((numerator/delta_max-4-d0)/12)
    d = d0+12*k
    delta = numerator/(d+4)
    assert k >= 0 and delta_min < delta < delta_max
    e = 4*delta-lam*g
    speed = 1-delta
    sign = -1 if complement else 1
    last_corner = None
    for j in range(1, int(d//3)+1):
        time = d-3*j
        if time <= 0:
            break
        phase = (sign*x+time*speed) % 4
        if j % 2 == 0:
            assert abs(phase-2) > g
        if phase in (0, 2) and last_corner is None:
            last_corner = time
    remaining = d
    if last_corner is not None:
        assert 2*last_corner < d
        remaining -= 2*last_corner
        sign = -sign
    hits = trace(g, False, (2-g-lam*g, 5), (sign*speed, F(sign)),
                 remaining, 4, e, source=source)
    assert hits == [0, 1, 0]
    return complement, d, last_corner


if __name__ == "__main__":
    samples = []
    for g in (F(1, 129), F(1, 257)):
        for lam in (F(1), F(3, 2), F(2)):
            for a, b in ((1, 1), (2, 1), (1, 2)):
                samples.append((g, lam, (2-a*g, 3-b*g)))
    g = F(1, 129)
    for source in ((g, g), (g, 3-g), (2-g, g), (1, 1),
                   (2-g*g, 3-g**3), (F(1, 2), F(3, 2))):
        samples.append((g, F(1), source))
    # This source forces the formal trajectory through a floor corner at time 185.
    samples.append((g, F(1), (F(78544, 54309), F(1))))
    runs = [launch(g, lam, tuple(map(F, source))) for g, lam, source in samples]
    assert runs[-1] == (False, 602, 185)
    assert {complement for complement, _, _ in runs} == {True, False}
    print(f"{len(runs)} physical-wall replays passed, including 18 same-scale corner cases.")
    print("Both complementary launches used. Forced corner removed: lower travel 602 -> 232.")
