# Second coordinator check on the six-reflex family (J = 1). The first run (hardcase.log) missed L = 20: prediction 80% for six of six failed, five reached T.
# Hand derivation before this run. Far passage with s = 1 + eps, 0 < eps < 1/32, maps arm phase u to u + 512*eps (mod 16), in two ways:
#   up->down (one roof reflection):  (L + 260)*eps = (4 - L) mod 16
#   down->up (one floor reflection): (L + 260)*eps = (12 - L) mod 16
# One of the two targets lies in (0, 8], so eps = target/(L + 260) < 1/32 for every integer L >= 1.
# Prediction (85%): the prescribed slope reaches T at L = 4, 7, 9, 20, 28.
from fractions import Fraction as F
import tracer, hardcase
tracer.room = hardcase.room
for L in (4, 7, 9, 20, 28):
    t1 = (4 - L) % 16; t2 = (12 - L) % 16
    kind, tau = ('up->down', t1) if 0 < t1 <= 8 else ('down->up', t2)
    eps = F(tau, L + 260); assert 0 < eps < F(1, 32)
    r = tracer.trace(L, 1 + eps, S=(12, 4), T=(12, 516))
    print('L %3d %-8s slope %9s | %s | bounces %d | min distance to a corner %.4f' % (L, kind, 1 + eps, r['result'], r['bounces'], r['mind']))
