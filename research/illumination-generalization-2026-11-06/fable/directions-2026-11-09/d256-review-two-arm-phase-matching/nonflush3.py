# Cheaper test in place of an Opus review of bbbb/two-arm-second-return.md (two far-wall contacts, every L > 0).
# Her formula: s = 1/2 + eps, eps = (v0 - u0)/(1024 + 2L + D_S + D_T), u0 = A0 + L/2, v0 = B0 - L/2 (mod 16), both in (0, 8).
# Leg table copied from her note. The first admissible leg pair in table order is used; no slope is searched.
# Left launches use the mirrored room; down launches use a negative slope.
# Prediction (85%), written before the run: five of five lengths reach T with exactly two far-wall contacts.
from fractions import Fraction as F
import tracer, nonflush
from nonflush import a, b, d
LOWER = [('right', 'up', 4, 2), ('left', 'up', 26, -3), ('left', 'down', 26, 7)]
UPPER = [('right', 'up', 4, -2), ('left', 'up', 28, 2), ('right', 'down', 36, 6), ('left', 'down', 28, -6)]
def rep(x):
    x = x % 16
    return x if 0 < x < 8 else None
for L in (5, 12, 20, 28, 100):
    pick = None
    for hs, vs, DS, A0 in LOWER:
        u0 = rep(A0 + F(L, 2))
        if u0 is None: continue
        for hT, vT, DT, B0 in UPPER:
            v0 = rep(B0 - F(L, 2))
            if v0 is not None and pick is None: pick = (hs, vs, DS, u0, hT, vT, DT, v0)
    hs, vs, DS, u0, hT, vT, DT, v0 = pick
    s = F(1, 2) + (v0 - u0) / (1024 + 2 * L + DS + DT)
    sign = 1 if hs == 'right' else -1
    tracer.room = (lambda L, sign=sign: [(sign * x, y) for x, y in nonflush.room(L)][::sign])
    r = tracer.trace(L, s if vs == 'up' else -s, S=(0, a), T=(0, b))
    far = sum(1 for kind, q in r['events'] if kind == 'v' and q[0] == sign * (4 + L + d))
    print('L', L, 'lower', hs, vs, 'upper', hT, vT, 'slope', s, '|', r['result'], '| bounces', r['bounces'], 'far-wall hits', far, 'min corner distance', round(float(r['mind']), 4))
