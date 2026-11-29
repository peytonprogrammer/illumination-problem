# All-length version of the n-excursion path on the nonflush room. Written before the run.
# Slope s = (67852 + 16m)/(4 + L + 256n), with n in [133, 260] and m >= 0 chosen by arithmetic so that
# |n(12 + 16m) - 265(4 + L)| < 4n. Then |s - 265/n| < 1/(64n), both far-mouth hits are strict, and 1.016 < s < 2.
# Intermediate near-wall heights: y_(n-1) = b + v - 512s < a because 512s > 520, and earlier heights are lower; y_1 > -a. No mouth hit.
# Far-chamber corners: a + |u| = 256(ns - 1), so a floor-corner hit needs s(n - k) = 1, impossible for s > 1.
# Existence for every L >= 1: 265(4 + L)/n sweeps [1.02(4+L), 1.99(4+L)] over n in [133, 260]; for L <= 11 take m = 0, for L >= 12 the sweep has length >= 15.5 and meets 12 + 16m within 4.
# Prediction (85%): five of five lengths reach T at the prescribed slope.
from fractions import Fraction as F
import tracer, nonflush
from nonflush import a, b, d
def pick(L):
    best = None
    for n in range(133, 261):
        x = F(265 * (4 + L), n)
        m = max(0, round((x - 12) / 16))
        e = abs(n * (12 + 16 * m) - 265 * (4 + L))
        if e < 4 * n and (best is None or F(e, n) < best[0]): best = (F(e, n), n, m)
    return best
for L in (2, 7, 12, 13, 100):
    e, n, m = pick(L)
    s = F(67852 + 16 * m, 4 + L + 256 * n)
    assert abs(s - F(265, n)) < F(1, 64 * n) and F(520, 512) < s < 2
    r = tracer.trace(L, s, S=(0, a), T=(0, b))
    far = sum(1 for kind, q in r['events'] if kind == 'v' and q[0] == 4 + L + d)
    print('L', L, 'n', n, 'm', m, 'slope', s, '|', r['result'], '| bounces', r['bounces'], 'far-wall hits', far, 'min corner distance', round(float(r['mind']), 4))
