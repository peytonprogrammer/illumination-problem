# Coordinator check on bbbb/two-arm-nonflush-lock.md (eight-reflex nonflush room, L = 1, the named hard case).
# Hand derivation before the run. The direct right-up legs give A = 4s and B = -4s for every s < 2 (the stub makes the travels equal),
# so A + B = 0 at every slope, not only near slope 1. Her test for opposite velocity signs (t = w = 8) then passes with margin 8
# inside any opposite-sign window. Her proof covers one far-wall excursion, where those windows sit at slopes 263 and 265.
# With n excursions (n - 1 reflections on the near wall of the far chamber) the floor alignment moves to s0 = 265/n < 2 for n >= 133.
# Equations: c = 512*n*(s - s0) + 8 in (0,16), v = c/2, u = -v, winding (4 + L + 256*n)*s = 12 (mod 16).
# For L = 1 and 133 <= n <= 165: s = 67852/(5 + 256*n).
# Prediction (75%): the prescribed slope reaches T for n = 133, 140, 150, 160, 165. Risk: an intermediate near-wall contact lands in a mouth.
from fractions import Fraction as F
import tracer
d, M, P = 256, 264, 528
H = d * P; a = d * M - 4; b = a + 2 * d
def room(L):
    L = int(L)
    return [(4 + L, 0), (4 + L + d, 0), (4 + L + d, H), (4 + L, H), (4 + L, b + 8), (-12, b + 8), (-12, b - 4), (4, b - 4), (4, b), (4 + L, b),
            (4 + L, a + 8), (-11, a + 8), (-11, a - 3), (0, a - 3), (0, a - 4), (1, a - 4), (1, a - 3), (3, a - 3), (3, a), (4 + L, a)]
tracer.room = room
if __name__ == '__main__':
    L = 1
    for n in (133, 140, 150, 160, 165):
        s = F(67852, 5 + 256 * n); s0 = F(265, n); assert abs(s - s0) < F(1, 64 * n) and s < 2
        r = tracer.trace(L, s, S=(0, a), T=(0, b))
        far = sum(1 for kind, q in r['events'] if kind == 'v' and q[0] == 4 + L + d)
        print('n %3d slope %12s | %s | bounces %d, far-wall hits %d | min distance to a corner %.4f' % (n, s, r['result'], r['bounces'], far, r['mind']))
