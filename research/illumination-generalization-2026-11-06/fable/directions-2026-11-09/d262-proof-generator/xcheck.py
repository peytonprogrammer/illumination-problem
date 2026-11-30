"""Compare engine hit lists with an independent exact sweep on random integer rooms.
ref(val) returns ((Pv, vhits), (Ph, hhits)) in the d238 convention: vertical numerators
from S to T, horizontal numerators from T to S."""
import random
from fractions import Fraction as Fr
from gen import peval


def crosscheck(V, H, names, ref, trials, seed=1, hi=3):
    rnd = random.Random(seed)
    bad = 0
    for t in range(trials):
        val = {v: Fr(rnd.randint(1, hi)) for v in names}
        (Pv, vh), (Ph, hh) = ref(val)
        for ax, P, want in ((V, Pv, set(vh)), (H, Ph, set(hh))):
            D, W1 = peval(ax.D, val), peval(ax.width(0), val)
            T1 = peval(ax.Tg[0], val) if ax.Tg else D
            K = int(P * T1 / (D * 2 * W1)) + 3
            mine = set()
            for w, N in ax.hits(val, K):
                assert N.denominator == 1
                if ax.name == 'h':  # reverse direction: sign of the velocity arriving at T
                    _, _, (alpha, fk) = ax.build(w)
                    N = -(1 if fk == 'D' else -1) * alpha * N
                mine.add(int(N) % P)
            if mine != want:
                bad += 1
                print('MISMATCH', ax.name, {k: int(v) for k, v in val.items()},
                      'mine-ref', sorted(mine - want)[:8], 'ref-mine', sorted(want - mine)[:8])
        print('room', t, 'hits v,h', len(vh), len(hh), 'ok' if not bad else 'bad=%d' % bad, flush=True)
    print('cross-check rooms', trials, 'mismatched axis lists', bad)
    return bad
