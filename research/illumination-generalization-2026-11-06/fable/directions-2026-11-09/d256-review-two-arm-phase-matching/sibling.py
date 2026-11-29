# Coordinator check of bbbb/two-arm-admissibility.md (unit-mouth sibling). Prediction before the run: all six lengths reach T (90%).
from fractions import Fraction as F
import tracer
def room(L):
    L = F(L)
    return [(-2, 2), (-1, 2), (-1, 1), (1, 1), (1, 3), (2 + L, 3), (2 + L, 10), (0, 10), (0, 9), (-2, 9),
            (-2, 8), (-1, 8), (-1, 7), (1, 7), (1, 9), (1 + L, 9), (1 + L, 4), (0, 4), (0, 3), (-2, 3)]
tracer.room = room
for L in (1, 2, 3, 10, 51, 100):
    eps = F(1, L + 4); s = (3 + eps) if L % 2 else -(3 + eps)
    r = tracer.trace(L, s)
    print('L %3d slope %8s | %s | bounces %d | min distance to a corner %.4f' % (L, s, r['result'], r['bounces'], r['mind']))
