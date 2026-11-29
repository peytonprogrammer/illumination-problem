# Coordinator check on bbbb/two-arm-convex-blocker.md (six-reflex family, J = 1).
# Hand derivation before the run: allow one roof reflection in the far chamber, so the ray leaves into the upper arm moving down.
# With right-up launches at both ends (travel 4 each): u = 8 - 256*eps, v = 8 + 256*eps, 0 < eps < 1/32, and (L + 260)*eps = 4 - L (mod 16).
# Prediction (80%): the prescribed slope reaches T at L = 1, 2, 3, 12, 20, 300.
from fractions import Fraction as F
import tracer
def room(L):
    L = F(L)
    return [(0, 0), (12, 0), (12, -1), (13, -1), (13, 0), (16, 0), (16, 4), (272 + L, 4), (272 + L, 524), (0, 524),
            (0, 512), (16, 512), (16, 516), (16 + L, 516), (16 + L, 12), (0, 12)]
tracer.room = room
for L in (1, 2, 3, 12, 20, 300):
    out = []
    j = 0
    while True:
        num = (4 - L) % 16 + 16 * j
        eps = F(num, L + 260)
        if eps >= F(1, 32): break
        if eps > 0: out.append(eps)
        j += 1
    if not out: print('L %3d: no eps in (0, 1/32)' % L); continue
    eps = out[0]; s = 1 + eps
    r = tracer.trace(L, s, S=(12, 4), T=(12, 516))
    print('L %3d slope %9s (%d candidate eps) | %s | bounces %d | min distance to a corner %.4f' % (L, s, len(out), r['result'], r['bounces'], r['mind']))
